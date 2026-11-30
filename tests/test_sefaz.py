from datetime import date
import ssl
import unittest
from unittest.mock import patch
from urllib.parse import urlsplit, urlparse
from xml.etree import ElementTree as ET

from strateo_nfe import Environment, Model, SefazClient, Service, route
from strateo_nfe.catalog import UF_CODES
from strateo_nfe.client import NFE_NS, SOAP_NS, SefazError
from strateo_nfe.identity import _mod11, regular_access_key, valid_cnpj, validate_access_key


def soap(tag, payload):
    return (f'<s:Envelope xmlns:s="{SOAP_NS}"><s:Body><response>'
            f'<{tag} xmlns="{NFE_NS}">{payload}</{tag}>'
            f'</response></s:Body></s:Envelope>').encode()


class CatalogTest(unittest.TestCase):
    def test_catalog_covers_each_uf_model_and_environment(self):
        self.assertEqual(len(UF_CODES), 27)
        checked = set()
        for uf in UF_CODES:
            for model in Model:
                for env in Environment:
                    with self.subTest(uf=uf, model=model, env=env):
                        item = route(uf, model, env)
                        self.assertEqual(set(item.endpoints), set(Service))
                        for endpoint in item.endpoints.values():
                            parsed = urlsplit(endpoint)
                            self.assertEqual(parsed.scheme, "https")
                            self.assertIsNotNone(parsed.hostname)
                        checked.add((uf, model, env))
        self.assertEqual(len(checked), 108)

    def test_model_specific_jurisdictions(self):
        for env in Environment:
            for uf, nfe, nfce in (
                ('MA', 'SVAN', 'SVRS'), ('BA', 'BA', 'SVRS'), ('PE', 'PE', 'SVRS'),
                ('MG', 'MG', 'MG'), ('RS', 'RS', 'RS'), ('SC', 'SVRS', 'SVRS'),
            ):
                self.assertEqual(route(uf, Model.NFE, env).authority, nfe)
                self.assertEqual(route(uf, Model.NFCE, env).authority, nfce)
        mg_status = route('MG', Model.NFCE, Environment.HOMOLOGATION).endpoints[Service.STATUS]
        self.assertEqual(urlparse(mg_status).hostname, 'hnfce.fazenda.mg.gov.br')

    def test_receita_reference_vector(self):
        self.assertTrue(valid_cnpj("12ABC34501DE35"))
        self.assertFalse(valid_cnpj("12ABC34501DE36"))
        self.assertFalse(valid_cnpj("１２ABC34501DE35"))

    def test_alphanumeric_nfe_key_uses_model_55(self):
        key = regular_access_key(
            uf="MA", issued_on=date(2026, 11, 30), cnpj="12ABC34501DE35",
            model=Model.NFE, series=1, number=1, numeric_code="00000001",
        )
        self.assertEqual(key, "21261112ABC34501DE35550010000000011000000010")
        validate_access_key(key, "MA", Model.NFE)
        with self.assertRaises(ValueError):
            validate_access_key(key, "MA", 65)


class SoapTest(unittest.TestCase):
    def setUp(self):
        self.client = SefazClient("MA", Model.NFE, Environment.HOMOLOGATION,
                                  ssl.create_default_context())

    def test_status_request_and_exact_response(self):
        raw = soap("retConsStatServ", "<tpAmb>2</tpAmb><cStat>107</cStat>")
        with patch.object(self.client, "_post", return_value=raw) as post:
            result = self.client.status()
        self.assertEqual(result.code, 107)
        self.assertEqual(result.soap, raw)
        url, action, xml = post.call_args.args
        self.assertIn("hom.sefazvirtual.fazenda.gov.br", url)
        self.assertTrue(action.endswith("/NFeStatusServico4/nfeStatusServicoNF"))
        self.assertEqual(ET.fromstring(xml).findtext(f".//{{{NFE_NS}}}cUF"), "21")

    def test_protocol_verifies_document_and_environment(self):
        prefix = "21" + "2611" + "12ABC34501DE35" + "55" + "001" + "000000001" + "1" + "00000001"
        key = prefix + _mod11(prefix)
        for env, response_key in ((2, key), (1, key), (2, "0" * 44)):
            with self.subTest(env=env, response_key=response_key):
                raw = soap("retConsSitNFe", f"<tpAmb>{env}</tpAmb><cStat>100</cStat>"
                           f"<protNFe><infProt><chNFe>{response_key}</chNFe></infProt></protNFe>")
                with patch.object(self.client, "_post", return_value=raw):
                    if env == 2 and response_key == key:
                        self.assertEqual(self.client.protocol(key).code, 100)
                    else:
                        with self.assertRaises(SefazError):
                            self.client.protocol(key)

    def test_rejects_dtd_and_unverified_tls(self):
        with patch.object(self.client, "_post", return_value=b"<!DOCTYPE foo><foo/>"):
            with self.assertRaises(SefazError):
                self.client.status()
        with self.assertRaises(ValueError):
            SefazClient("MA", Model.NFE, Environment.HOMOLOGATION,
                        ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER))
