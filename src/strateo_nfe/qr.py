"""Online NFC-e QR payloads from an explicit state consultation URL."""

from hashlib import sha1
import re
from urllib.parse import urlsplit

from .catalog import Environment, Model
from .identity import validate_access_key


def online_qr_url(consultation_url: str, *, uf: str, environment: Environment,
                  access_key: str, version: int, csc_id: str | None = None,
                  csc: str | None = None) -> str:
    """Format ZX02. The caller selects the URL and version approved for the UF."""
    target = urlsplit(consultation_url)
    if (target.scheme not in ("http", "https") or not target.hostname
            or target.username or target.password or "?" in consultation_url
            or "#" in consultation_url or any(char.isspace() for char in consultation_url)):
        raise ValueError("expected a state consultation URL without parameters")
    validate_access_key(access_key, uf, Model.NFCE)
    if access_key[34] != "1":
        raise ValueError("online QR requires a regular-emission access key")
    if type(version) is not int or version not in (2, 3):
        raise ValueError("expected QR version 2 or 3")
    payload = f"{access_key}|{version}|{Environment(environment).value}"
    if version == 2:
        if (not csc_id or not re.fullmatch(r"[0-9]{1,6}", csc_id) or int(csc_id) == 0
                or not csc or not re.fullmatch(r"[A-Za-z0-9-]{1,128}", csc)):
            raise ValueError("QR v2 requires CSC ID and CSC")
        payload += f"|{int(csc_id)}"
        # The legacy QR v2 authority contract specifies SHA-1 over this payload.
        payload += "|" + sha1((payload + csc).encode("ascii")).hexdigest().upper()
    elif csc_id is not None or csc is not None:
        raise ValueError("QR v3 accepts no CSC")
    return consultation_url + "?p=" + payload
