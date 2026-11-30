# Strateo NF-e

<p align="center">
  <img src="assets/icon.svg" width="128" alt="Documento fiscal com símbolo de uma caixa">
</p>

<p align="center">
  Cliente Python para consultas de NF-e (modelo 55) à SEFAZ.
</p>

<p align="center">
  <a href="pyproject.toml"><img src="https://img.shields.io/badge/python-3.11%2B-104A58" alt="Python 3.11+"></a>
  <a href="pyproject.toml"><img src="https://img.shields.io/badge/version-0.1.0.dev0-104A58" alt="0.1.0.dev0"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-104A58" alt="MIT"></a>
</p>

<p align="center">
  <strong>Português (Brasil)</strong> · <a href="README.en-US.md">English (US)</a>
</p>

Biblioteca independente, em desenvolvimento. Requer Python 3.11 ou superior e usa a biblioteca padrão do Python. O catálogo cobre os 26 estados e o Distrito Federal em produção e homologação.

## Recursos

- Seleção da autorizadora e dos endpoints pelo código da UF do emitente e pelo ambiente, com links para as fontes oficiais.
- Consultas SOAP de status e protocolo por chave de acesso, com autenticação mútua por certificado e preservação dos bytes da resposta.
- Geração de chaves para emissão normal por CNPJ, inclusive alfanumérico.

## Início rápido

Clone o repositório e instale a biblioteca em um ambiente virtual:

```sh
git clone https://github.com/strateo/nfe.git
cd nfe
python -m venv .venv
.venv/Scripts/python -m pip install .
.venv/Scripts/python -m strateo_nfe MA 55 2
```

No Linux e no macOS, use `.venv/bin/python`. O comando final exibe a autorizadora de homologação do Maranhão (SVAN) sem enviar requisições à SEFAZ.

## Uso

Configure o certificado e a chave privada do emitente no contexto TLS. Se necessário, informe o arquivo da cadeia de confiança da autorizadora em `ssl.create_default_context(cafile=...)`.

```python
import ssl

from strateo_nfe import Environment, Model, SefazClient

context = ssl.create_default_context()
context.load_cert_chain(certfile="issuer-cert.pem", keyfile="issuer-key.pem")

client = SefazClient("MA", Model.NFE, Environment.HOMOLOGATION, context)
response = client.status()
print(response.code, response.reason)
```

Use `client.protocol(chave)` para consultar o protocolo de uma NF-e pela chave. O retorno inclui o código da SEFAZ, o motivo e a resposta SOAP original. Erros de transporte ou de protocolo geram `SefazError`.

## Homologação na SEFAZ

A cobertura dos endpoints foi verificada em testes locais. A aceitação pela SEFAZ ainda não foi comprovada com um emitente credenciado. A biblioteca implementa consultas; emissão, processamento de recibo, eventos, inutilização e geração de DANFE ainda precisam ser implementados e homologados.

### Cobertura por UF

✅ Consultas de status e protocolo com endpoints de produção e homologação.

| UF | Estado ou DF | Autorizadora | Diagnóstico |
| --- | --- | --- | --- |
| AC | Acre | SVRS | ✅ |
| AL | Alagoas | SVRS | ✅ |
| AM | Amazonas | AM | ✅ |
| AP | Amapá | SVRS | ✅ |
| BA | Bahia | BA | ✅ |
| CE | Ceará | SVRS | ✅ |
| DF | Distrito Federal | SVRS | ✅ |
| ES | Espírito Santo | SVRS | ✅ |
| GO | Goiás | GO | ✅ |
| MA | Maranhão | SVAN | ✅ |
| MG | Minas Gerais | MG | ✅ |
| MS | Mato Grosso do Sul | MS | ✅ |
| MT | Mato Grosso | MT | ✅ |
| PA | Pará | SVRS | ✅ |
| PB | Paraíba | SVRS | ✅ |
| PE | Pernambuco | PE | ✅ |
| PI | Piauí | SVRS | ✅ |
| PR | Paraná | PR | ✅ |
| RJ | Rio de Janeiro | SVRS | ✅ |
| RN | Rio Grande do Norte | SVRS | ✅ |
| RO | Rondônia | SVRS | ✅ |
| RR | Roraima | SVRS | ✅ |
| RS | Rio Grande do Sul | RS | ✅ |
| SC | Santa Catarina | SVRS | ✅ |
| SE | Sergipe | SVRS | ✅ |
| SP | São Paulo | SP | ✅ |
| TO | Tocantins | SVRS | ✅ |

## Desenvolvimento

### Testes locais

```powershell
$env:PYTHONPATH = (Resolve-Path src).Path
python -B -m unittest discover -s tests
```

Os testes cobrem as 54 combinações de UF e ambiente, simulam respostas da SEFAZ e exercitam mTLS em loopback com um certificado descartável gerado pelo OpenSSL.

## Documentação

| Guia | Escopo |
| --- | --- |
| [Referências da SEFAZ](docs/sefaz.md) | Fontes oficiais, catálogo por UF e roteiro para homologação. |
| [NFC-e](https://github.com/strateo/nfce) | Biblioteca separada para o modelo 65. |

## Licença

O código é distribuído sob a [licença MIT](LICENSE).
