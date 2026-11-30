"""Authorizer routing by model, issuing UF and environment."""

from csv import DictReader
from dataclasses import dataclass
from enum import IntEnum, StrEnum
from functools import lru_cache
from importlib.resources import files
from types import MappingProxyType
from typing import Mapping


class Model(IntEnum):
    NFE = 55
    NFCE = 65


class Environment(IntEnum):
    PRODUCTION = 1
    HOMOLOGATION = 2


class Service(StrEnum):
    STATUS = "status"
    AUTHORIZATION = "authorization"
    RECEIPT = "receipt"
    PROTOCOL = "protocol"
    EVENT = "event"
    NUMBER_VOIDING = "number_voiding"


UF_CODES = MappingProxyType({
    "RO": "11", "AC": "12", "AM": "13", "RR": "14", "PA": "15", "AP": "16",
    "TO": "17", "MA": "21", "PI": "22", "CE": "23", "RN": "24", "PB": "25",
    "PE": "26", "AL": "27", "SE": "28", "BA": "29", "MG": "31", "ES": "32",
    "RJ": "33", "SP": "35", "PR": "41", "SC": "42", "RS": "43", "MS": "50",
    "MT": "51", "GO": "52", "DF": "53",
})
_NFE_DIRECT = frozenset("AM BA GO MG MS MT PE PR RS SP".split())
_NFCE_DIRECT = frozenset("AM GO MG MS MT PR RS SP".split())


@dataclass(frozen=True)
class Route:
    uf: str
    model: Model
    environment: Environment
    authority: str
    endpoints: Mapping[Service, str]
    source: str


@lru_cache(maxsize=1)
def _endpoint_catalog():
    with files("strateo_nfe").joinpath("data/endpoints.tsv").open(encoding="utf-8", newline="") as file:
        rows = DictReader(file, delimiter="\t")
        return {
            (Model(int(row["model"])), Environment(int(row["environment"])), row["authority"]):
            (MappingProxyType({service: row[service.value] for service in Service}), row["source"])
            for row in rows
        }


def route(uf: str, model: Model, environment: Environment) -> Route:
    """Return regular emission endpoints, including the underlying source."""
    if uf not in UF_CODES:
        raise ValueError("unknown issuing UF")
    model, environment = Model(model), Environment(environment)
    if model == Model.NFE:
        authority = uf if uf in _NFE_DIRECT else "SVAN" if uf == "MA" else "SVRS"
    else:
        authority = uf if uf in _NFCE_DIRECT else "SVRS"
    endpoints, source = _endpoint_catalog()[model, environment, authority]
    return Route(uf, model, environment, authority, endpoints, source)
