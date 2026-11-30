# Strateo NF-e

<p align="center">
  <img src="assets/icon.svg" width="128" alt="Documento fiscal com símbolo de uma caixa">
</p>

<p align="center">
  Cliente Python para consultas de NF-e (modelo 55) e NFC-e (modelo 65) à SEFAZ.
</p>

<p align="center">
  <a href="pyproject.toml"><img src="https://img.shields.io/badge/python-3.11%2B-104A58" alt="Python 3.11+"></a>
  <a href="pyproject.toml"><img src="https://img.shields.io/badge/version-0.1.0.dev0-104A58" alt="0.1.0.dev0"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-104A58" alt="MIT"></a>
</p>

<p align="center">
  <strong>Português (Brasil)</strong> · <a href="README.en-US.md">English (US)</a>
</p>

O pacote `strateo-nfe` reúne NF-e (modelo 55) e NFC-e (modelo 65) em uma biblioteca Python. O catálogo cobre os dois modelos nos 26 estados e no Distrito Federal, em produção e homologação. A biblioteca está em desenvolvimento e usa a biblioteca padrão do Python 3.11 ou superior.

## Recursos

- Seleção da autorizadora e dos endpoints pela UF do emitente, pelo modelo e pelo ambiente, com links para as fontes oficiais.
- Consultas SOAP de status e protocolo por chave de acesso, com autenticação mútua por certificado e preservação dos bytes da resposta.
- Geração de chaves para emissão normal por CNPJ, inclusive alfanumérico.
- Geração da URL do QR Code online de NFC-e nas versões 2 e 3.

## Início rápido

Clone o repositório e instale a biblioteca em um ambiente virtual.

```sh
git clone https://github.com/strateo/nfe.git
cd nfe
python -m venv .venv
.venv/Scripts/python -m pip install .
.venv/Scripts/python -m strateo_nfe MA 55 2
.venv/Scripts/python -m strateo_nfe MA 65 2
```

No Linux e no macOS, use `.venv/bin/python`. Os comandos exibem as autorizadoras de homologação do Maranhão, SVAN para NF-e e SVRS para NFC-e, sem enviar requisições à SEFAZ.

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

Selecione `Model.NFE` para NF-e ou `Model.NFCE` para NFC-e. Use `client.protocol(chave)` com uma chave da UF e do modelo selecionados. O retorno inclui o código da SEFAZ, o motivo e a resposta SOAP original. Erros de transporte ou de protocolo geram `SefazError`.

### QR Code da NFC-e

`strateo_nfe.qr.online_qr_url` monta a URL para emissão normal. Informe a URL de consulta e a versão aceitas pela UF no ambiente escolhido. A versão 2 usa o ID do CSC e o CSC. A versão 3 usa a chave, a versão e o ambiente.

### Migração do pacote NFC-e

O repositório separado de NFC-e foi encerrado. Substitua a dependência `strateo-nfce` por `strateo-nfe`, atualize os imports de `strateo_nfce` para `strateo_nfe` e use `Model.NFCE` nas consultas.

## Homologação na SEFAZ

Os testes locais verificam as rotas e os contratos de consulta. A homologação com um emitente credenciado ainda está pendente. Emissão, processamento de recibos, eventos, inutilização e geração de DANFE ainda precisam de implementação e homologação.

### Cobertura por UF

✅ indica suporte às consultas de status e protocolo em produção e homologação. A sigla ao lado identifica a autorizadora.

| UF | Estado ou DF | NF-e (55) | NFC-e (65) |
| --- | --- | --- | --- |
| AC | Acre | ✅ SVRS | ✅ SVRS |
| AL | Alagoas | ✅ SVRS | ✅ SVRS |
| AM | Amazonas | ✅ AM | ✅ AM |
| AP | Amapá | ✅ SVRS | ✅ SVRS |
| BA | Bahia | ✅ BA | ✅ SVRS |
| CE | Ceará | ✅ SVRS | ✅ SVRS |
| DF | Distrito Federal | ✅ SVRS | ✅ SVRS |
| ES | Espírito Santo | ✅ SVRS | ✅ SVRS |
| GO | Goiás | ✅ GO | ✅ GO |
| MA | Maranhão | ✅ SVAN | ✅ SVRS |
| MG | Minas Gerais | ✅ MG | ✅ MG |
| MS | Mato Grosso do Sul | ✅ MS | ✅ MS |
| MT | Mato Grosso | ✅ MT | ✅ MT |
| PA | Pará | ✅ SVRS | ✅ SVRS |
| PB | Paraíba | ✅ SVRS | ✅ SVRS |
| PE | Pernambuco | ✅ PE | ✅ SVRS |
| PI | Piauí | ✅ SVRS | ✅ SVRS |
| PR | Paraná | ✅ PR | ✅ PR |
| RJ | Rio de Janeiro | ✅ SVRS | ✅ SVRS |
| RN | Rio Grande do Norte | ✅ SVRS | ✅ SVRS |
| RO | Rondônia | ✅ SVRS | ✅ SVRS |
| RR | Roraima | ✅ SVRS | ✅ SVRS |
| RS | Rio Grande do Sul | ✅ RS | ✅ RS |
| SC | Santa Catarina | ✅ SVRS | ✅ SVRS |
| SE | Sergipe | ✅ SVRS | ✅ SVRS |
| SP | São Paulo | ✅ SP | ✅ SP |
| TO | Tocantins | ✅ SVRS | ✅ SVRS |

## Desenvolvimento

### Testes locais

```powershell
$env:PYTHONPATH = (Resolve-Path src).Path
python -B -m unittest discover -s tests
```

Os testes cobrem as 108 combinações de UF, modelo e ambiente, simulam respostas da SEFAZ e exercitam mTLS em loopback com um certificado descartável gerado pelo OpenSSL.

## Documentação

| Guia | Escopo |
| --- | --- |
| [Referências da SEFAZ](docs/sefaz.md) | Fontes oficiais, catálogo por UF e roteiro para homologação. |

## Licença

O código é distribuído sob a [licença MIT](LICENSE).
