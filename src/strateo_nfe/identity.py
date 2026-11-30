"""CNPJ and SEFAZ access-key validation."""

from datetime import date
import re

from .catalog import Model, UF_CODES


def _mod11(value: str) -> str:
    remainder = sum((ord(char) - 48) * (2 + index % 8)
                    for index, char in enumerate(reversed(value))) % 11
    return str(0 if remainder < 2 else 11 - remainder)


def valid_cnpj(value: str) -> bool:
    """Check a canonical numeric or alphanumeric CNPJ using Receita's modulus."""
    if not re.fullmatch(r"[A-Z0-9]{12}[0-9]{2}", value) or len(set(value)) == 1:
        return False
    first = _mod11(value[:12])
    return value[12:] == first + _mod11(value[:12] + first)


def validate_access_key(value: str, uf: str, model: Model) -> None:
    """Check key shape, check digit, issuing UF and document model."""
    if not re.fullmatch(r"[0-9]{6}[A-Z0-9]{12}[0-9]{26}", value):
        raise ValueError("expected a 44-character NF-e or NFC-e access key")
    if value[:2] != UF_CODES.get(uf) or value[20:22] != str(int(Model(model))):
        raise ValueError("access key belongs to a different UF or model")
    if value[-1] != _mod11(value[:-1]):
        raise ValueError("invalid access key check digit")


def regular_access_key(*, uf: str, issued_on: date, cnpj: str, model: Model,
                       series: int, number: int, numeric_code: str) -> str:
    """Build the identity of a regular-emission document for a CNPJ issuer."""
    if uf not in UF_CODES or not valid_cnpj(cnpj):
        raise ValueError("invalid issuing UF or CNPJ")
    if type(series) is not int or not 0 <= series <= 999:
        raise ValueError("series must fit three digits")
    if type(number) is not int or not 1 <= number <= 999999999:
        raise ValueError("document number must be between 1 and 999999999")
    if not re.fullmatch(r"[0-9]{8}", numeric_code):
        raise ValueError("numeric code must contain eight digits")
    prefix = (f"{UF_CODES[uf]}{issued_on:%y%m}{cnpj}{Model(model).value}"
              f"{series:03d}{number:09d}1{numeric_code}")
    return prefix + _mod11(prefix)
