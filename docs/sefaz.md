# NF-e SEFAZ scope and official references

Checked 2026-11-30. The table records regular authorization routing and a
jurisdiction reference. A reference is not a certificate of implementation or
homologation. An issuing UF is the establishment's UF. The destination UF is
fiscal input, not the routing key.

## National and federal sources

- [Manual de Orientação do Contribuinte](https://moc.sped.fazenda.pr.gov.br/NFe_NFCe/VisaoGeral.html) and [validation rules](https://moc.sped.fazenda.pr.gov.br/NFe_NFCe/NFe_NFCe/RegrasDeValida%C3%A7%C3%A3o.html). Follow the operation and model-specific rules and the WSDL for the actual authorizer. Record the implementing UF and date for optional rules.
- [Ajuste SINIEF 07/05](https://www.confaz.fazenda.gov.br/legislacao/ajustes/2005/AJ007_05) and [SVRS cooperation agreement](https://sefaz.es.gov.br/Media/Convenios/Acordo%20de%20Coopera%C3%A7%C3%A3o%20T%C3%A9cnica%2001-2020.pdf). Check the state's issuer and contingency rules in addition to the national standard.
- [Receita Federal alphanumeric CNPJ](https://www.gov.br/receitafederal/pt-br/acesso-a-informacao/acoes-e-programas/programas-e-atividades/cnpj-alfanumerico), [official check-digit vectors](https://www.gov.br/receitafederal/pt-br/centrais-de-conteudo/publicacoes/documentos-tecnicos/cnpj), [joint technical note on DF-e access keys](https://www.nfe.fazenda.gov.br/PORTAl/exibirArquivo.aspx?AspxAutoDetectCookieSupport=1&conteudo=5ZkvIZt10mQ%3D). CNPJ and invoice keys are strings. For the access key, apply ASCII minus 48 before the MOC modulo-11 calculation.
- [Receita Federal RTC calendar](https://www.gov.br/receitafederal/pt-br/acesso-a-informacao/acoes-e-programas/reforma-tributaria-do-consumo/orientacoes-da-reforma-tributaria/cronograma), [technical notes](https://www.nfe.fazenda.gov.br/portal/listaConteudo.aspx?AspxAutoDetectCookieSupport=1&tipoConteudo=04BIflQt1aY%3D), [official schema packages](https://www.nfe.fazenda.gov.br/portal/listaConteudo.aspx?AspxAutoDetectCookieSupport=1&tipoConteudo=BMPFMBoln3w%3D). Track legal obligations, rule activation, and schema availability independently. The indexed list showed 010g v1.03 dated 26 October 2026 and other earlier packages and event bundles in use. This checkout does not vendor them. Pin exact official archives and fingerprints when adding XML validation for a given operation.

## Routing catalog

The six operation URLs in each catalog row were extracted from the official
[model 55 directory](https://dfe-portal.svrs.rs.gov.br/NFE/Servicos).
The catalog records production and homologation separately. Regular delegation
follows the [NF-e national directory](https://www.nfe.fazenda.gov.br/portal/WebServices.aspx?AspxAutoDetectCookieSupport=1&wsdl=).
Individual state technical evidence is strongest where the table links to a
dedicated guide. A general portal entry still requires local-rule review.

| UF | NF-e authority | State source or evidence |
| --- | --- | --- |
| AC | SVRS | [State authority](https://dfe.sefaz.ac.gov.br/) |
| AL | SVRS | [State authority](https://www.sefaz.al.gov.br/) |
| AP | SVRS | [State authority](https://sefaz.portal.ap.gov.br/) |
| AM | AM | [State authority](https://www.sefaz.am.gov.br/) |
| BA | BA | [State authority](https://www.sefaz.ba.gov.br/inspetoria-eletronica/icms/documentos-fiscais/nota-fiscal-eletronica/) |
| CE | SVRS | [State authority](https://www.sefaz.ce.gov.br/) |
| DF | SVRS | [State authority](https://receita.fazenda.df.gov.br/) |
| ES | SVRS | [State authority](https://sefaz.es.gov.br/) |
| GO | GO | [State authority](https://goias.gov.br/economia/enderecos-da-versao-4-0-em-homologacao/) |
| MA | SVAN | [State authority](http://www.sefaz.ma.gov.br/) |
| MG | MG | [State authority](https://portalsped.fazenda.mg.gov.br/spedmg/nfe/webservices/) |
| MS | MS | [State authority](https://www.sefaz.ms.gov.br/documentos-fiscais-eletronicos/nf-e/) |
| MT | MT | [State authority](https://sefaz.mt.gov.br/portal/nfe/arqDownloads/credenciamento/Manual_de_Credenciamento.pdf) |
| PA | SVRS | [State authority](http://www.sefa.pa.gov.br/) |
| PB | SVRS | [State authority](https://www.sefaz.pb.gov.br/) |
| PE | PE | [State authority](https://www.sefaz.pe.gov.br/Servicos/nota-fiscal-eletronica/Paginas/url-web-services-prod-homolog.aspx) |
| PI | SVRS | [State authority](http://www.sefaz.pi.gov.br/) |
| PR | PR | [State authority](https://moc.sped.fazenda.pr.gov.br/NFe_NFCe/VisaoGeral.html) |
| RJ | SVRS | [State authority](https://atendimentodfe.fazenda.rj.gov.br/ForAtendimentoDFE/contribuinte/formulario) |
| RN | SVRS | [State authority](https://www.sefaz.rn.gov.br/) |
| RO | SVRS | [State authority](http://www.sefin.ro.gov.br/) |
| RR | SVRS | [State authority](https://www.sefaz.rr.gov.br/) |
| RS | RS | [State authority](https://www.sefaz.rs.gov.br/asp/sef_root/inf/SEF-NFE_informacoes.htm) |
| SC | SVRS | [State authority](https://www.sef.sc.gov.br/) |
| SE | SVRS | [State authority](https://www.sefaz.se.gov.br/SitePages/faq.aspx) |
| SP | SP | [State authority](https://portal.fazenda.sp.gov.br/servicos/nfe/Paginas/URL-WEBSERVICES.aspx) |
| TO | SVRS | [State authority](https://portal.sefaz.to.gov.br/contribuinte) |

## Before enabling issuance for a UF

1. Verify the authority and the specific WSDL operations in each environment.
   Cadastro, event distribution and contingency have separate routing. A
   regular authorization endpoint does not establish those routes.
2. Establish issuer and establishment eligibility (CNPJ/CPF as applicable,
   IE, CRT, credentials, certificate trust) and the accountant-approved
   transaction profiles. Keep tax data explicit.
3. Verify the applicable DANFE and SEFAZ contingency rules.
4. With a credentialed test issuer, verify status, successful authorization,
   deliberate rejection, lost-response recovery, correct XML/protocol pairing,
   applicable events and consultation of the authorized document.
5. Record proof for each of the 27 UFs before marking it
   homologated. Presently no UF has live acceptance evidence in this repo.
