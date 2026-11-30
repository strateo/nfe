# Strateo NF-e

Python tools for NF-e (55) on Brazil's state SEFAZ networks.

## Quick start

From the repository root in PowerShell:

```powershell
$env:PYTHONPATH = (Resolve-Path src).Path
python -B -m strateo_nfe MA 55 2
python -B -m unittest discover -s tests
```

The module CLI prints the regular authorizer and endpoint provenance. The library
performs status and access-key protocol queries using a caller-supplied SSL
context with hostname and server certificate verification enabled. Configure
the context with the issuer's certificate chain and private key. Timeout and
SOAP errors raise `SefazError`; a fiscal status code is separate from transport
success. The result retains the original SOAP bytes for the caller.

For offline document preparation, `regular_access_key()` builds model
55 keys for CNPJ issuers, including alphanumeric CNPJ. The sibling
[`strateo/nfce`](https://github.com/strateo/nfce) project owns model 65.

## Status

The catalog covers model 55 in both environments for all 26 states and the
Federal District. The test suite exercises all 54 routes offline.
The library currently implements two read-only SEFAZ operations. Authorization,
receipt polling, event submission, numbering voiding, issuer provisioning,
offline contingency and DANFE generation have separate acceptance gates.

[Official sources, exceptions and all-UF coverage](docs/sefaz.md) · [MIT license](LICENSE)
