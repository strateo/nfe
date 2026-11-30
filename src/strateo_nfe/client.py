"""Bounded SOAP 1.2 status and protocol queries with caller-owned mTLS."""

from dataclasses import dataclass, field
from http.client import HTTPSConnection, HTTPException
import math
import re
import ssl
from urllib.parse import urlsplit
from xml.etree import ElementTree as ET

from .catalog import Environment, Model, Service, UF_CODES, route
from .identity import validate_access_key

NFE_NS = "http://www.portalfiscal.inf.br/nfe"
SOAP_NS = "http://www.w3.org/2003/05/soap-envelope"
MAX_RESPONSE = 2 * 1024 * 1024
_STATUS = ("NFeStatusServico4", "nfeStatusServicoNF", "consStatServ", "retConsStatServ")
_PROTOCOL = ("NFeConsultaProtocolo4", "nfeConsultaNF", "consSitNFe", "retConsSitNFe")


class SefazError(Exception):
    """No usable, matching SEFAZ SOAP response was received."""


@dataclass(frozen=True)
class Response:
    code: int
    reason: str
    soap: bytes = field(repr=False)


def _parse_xml(raw: bytes) -> ET.Element:
    try:
        text = raw.decode("utf-8-sig")
        if "\x00" in text or "<!" in text.replace("<![CDATA[", ""):
            raise SefazError("unexpected XML declaration or markup")
        return ET.fromstring(text)
    except (UnicodeError, ET.ParseError) as exc:
        raise SefazError("invalid UTF-8 XML response") from exc


class SefazClient:
    def __init__(self, uf: str, model: Model, environment: Environment,
                 context: ssl.SSLContext, *, timeout: float = 15):
        if context.verify_mode != ssl.CERT_REQUIRED or not context.check_hostname:
            raise ValueError("SEFAZ requires certificate and hostname verification")
        if not math.isfinite(timeout) or timeout <= 0:
            raise ValueError("timeout must be finite and positive")
        self.route = route(uf, model, environment)
        self._context = context
        self._timeout = timeout

    def status(self) -> Response:
        result, raw = self._call(Service.STATUS, _STATUS, {
            "tpAmb": str(int(self.route.environment)), "cUF": UF_CODES[self.route.uf],
            "xServ": "STATUS",
        })
        return self._response(result, raw)

    def protocol(self, access_key: str) -> Response:
        validate_access_key(access_key, self.route.uf, self.route.model)
        result, raw = self._call(Service.PROTOCOL, _PROTOCOL, {
            "tpAmb": str(int(self.route.environment)), "xServ": "CONSULTAR", "chNFe": access_key,
        })
        found_keys = result.findall(f".//{{{NFE_NS}}}chNFe")
        if any(node.text != access_key for node in found_keys):
            raise SefazError("protocol response identifies a different invoice")
        response = self._response(result, raw)
        if response.code in (100, 101, 110, 150, 151):
            protocol_key = result.findtext(f"{{{NFE_NS}}}protNFe/{{{NFE_NS}}}infProt/{{{NFE_NS}}}chNFe")
            if protocol_key != access_key:
                raise SefazError("terminal response has no matching protocol key")
        return response

    def _call(self, service, contract, values):
        wsdl, operation, request_tag, response_tag = contract
        namespace = f"{NFE_NS}/wsdl/{wsdl}"
        envelope = ET.Element(f"{{{SOAP_NS}}}Envelope")
        body = ET.SubElement(envelope, f"{{{SOAP_NS}}}Body")
        message = ET.SubElement(body, f"{{{namespace}}}nfeDadosMsg")
        request = ET.SubElement(message, f"{{{NFE_NS}}}{request_tag}", versao="4.00")
        for tag, value in values.items():
            ET.SubElement(request, f"{{{NFE_NS}}}{tag}").text = value
        payload = ET.tostring(envelope, encoding="utf-8", xml_declaration=True)
        raw = self._post(self.route.endpoints[service], f"{namespace}/{operation}", payload)
        reply = _parse_xml(raw)
        if reply.tag != f"{{{SOAP_NS}}}Envelope":
            raise SefazError("expected SOAP 1.2 envelope")
        body = reply.find(f"{{{SOAP_NS}}}Body")
        if body is None or len(body) != 1 or body[0].tag == f"{{{SOAP_NS}}}Fault":
            raise SefazError("invalid SOAP body or SOAP fault")
        results = body.findall(f".//{{{NFE_NS}}}{response_tag}")
        if len(results) != 1:
            raise SefazError("expected exactly one SEFAZ reply")
        result = results[0]
        if result.findtext(f"{{{NFE_NS}}}tpAmb") != str(int(self.route.environment)):
            raise SefazError("response identifies a different environment")
        return result, raw

    @staticmethod
    def _response(result, raw):
        code = result.findtext(f"{{{NFE_NS}}}cStat", "")
        if not re.fullmatch(r"[0-9]{3,4}", code):
            raise SefazError("missing or malformed status code")
        return Response(int(code), result.findtext(f"{{{NFE_NS}}}xMotivo", ""), raw)

    def _post(self, url, action, payload):
        target = urlsplit(url)
        if target.scheme != "https" or not target.hostname or target.username or target.password:
            raise SefazError("untrusted endpoint")
        path = target.path or "/"
        if target.query:
            path += "?" + target.query
        connection = HTTPSConnection(target.hostname, target.port, timeout=self._timeout,
                                     context=self._context)
        try:
            connection.request("POST", path, body=payload, headers={
                "Content-Type": f'application/soap+xml; charset=utf-8; action="{action}"',
                "Accept": "application/soap+xml",
                "Accept-Encoding": "identity",
            })
            response = connection.getresponse()
            if response.status != 200:
                raise SefazError(f"SEFAZ HTTP {response.status}")
            raw = response.read(MAX_RESPONSE + 1)
            if len(raw) > MAX_RESPONSE:
                raise SefazError("SEFAZ response exceeds size limit")
            return raw
        except (OSError, HTTPException) as exc:
            raise SefazError("SEFAZ transport failure") from exc
        finally:
            connection.close()
