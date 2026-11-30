from datetime import date
from hashlib import sha1
import unittest

from strateo_nfe import Environment, Model
from strateo_nfe.identity import regular_access_key, validate_access_key
from strateo_nfe.qr import online_qr_url


class KeyAndQrTest(unittest.TestCase):
    def setUp(self):
        self.key = regular_access_key(
            uf="PR", issued_on=date(2026, 11, 30), cnpj="12ABC34501DE35",
            model=Model.NFCE, series=1, number=17, numeric_code="01234567",
        )
        self.args = {"uf": "PR", "environment": Environment.HOMOLOGATION,
                     "access_key": self.key}
        self.url = "https://consulta.example.test/qr"

    def test_alpha_key_has_official_fields(self):
        self.assertEqual(self.key[:-1], "41261112ABC34501DE3565001000000017101234567")
        validate_access_key(self.key, "PR", Model.NFCE)
        with self.assertRaises(ValueError):
            validate_access_key(self.key, "PR", Model.NFE)

    def test_v3_online_has_three_fields(self):
        self.assertEqual(online_qr_url(self.url, version=3, **self.args),
                         self.url + "?p=" + self.key + "|3|2")

    def test_v2_online_appends_csc_id_and_digest_without_disclosing_csc(self):
        fields = self.key + "|2|2|9"
        digest = sha1((fields + "synthetic-CSC").encode()).hexdigest().upper()
        url = online_qr_url(self.url, version=2, csc_id="000009", csc="synthetic-CSC", **self.args)
        self.assertEqual(url, self.url + "?p=" + fields + "|" + digest)

    def test_wrong_state_or_unverified_url_shape_fails(self):
        with self.assertRaises(ValueError):
            online_qr_url(self.url, version=3, **{**self.args, "uf": "MG"})
        with self.assertRaises(ValueError):
            online_qr_url(self.url + "?p=", version=3, **self.args)
