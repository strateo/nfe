# NF-e and NFC-e SEFAZ scope and official references

Checked 2026-11-30. The table records regular authorization routing and a
jurisdiction reference. A reference is not a certificate of implementation or
homologation. An issuing UF is the establishment's UF. The destination UF is
fiscal input, not the routing key.

## National and federal sources

- [Manual de Orientação do Contribuinte](https://moc.sped.fazenda.pr.gov.br/NFe_NFCe/VisaoGeral.html) and [validation rules](https://moc.sped.fazenda.pr.gov.br/NFe_NFCe/NFe_NFCe/RegrasDeValida%C3%A7%C3%A3o.html). Follow the operation and model-specific rules and the WSDL for the actual authorizer. Record the implementing UF and date for optional rules.
- [Ajuste SINIEF 07/05](https://www.confaz.fazenda.gov.br/legislacao/ajustes/2005/AJ007_05), [NFC-e legal references](https://dfe-portal.svrs.rs.gov.br/NFCe/Legislacao) and [SVRS cooperation agreement](https://sefaz.es.gov.br/Media/Convenios/Acordo%20de%20Coopera%C3%A7%C3%A3o%20T%C3%A9cnica%2001-2020.pdf). Check the state's issuer and contingency rules in addition to the national standard.
- [Receita Federal alphanumeric CNPJ](https://www.gov.br/receitafederal/pt-br/acesso-a-informacao/acoes-e-programas/programas-e-atividades/cnpj-alfanumerico), [official check-digit vectors](https://www.gov.br/receitafederal/pt-br/centrais-de-conteudo/publicacoes/documentos-tecnicos/cnpj), [joint technical note on DF-e access keys](https://www.nfe.fazenda.gov.br/PORTAl/exibirArquivo.aspx?AspxAutoDetectCookieSupport=1&conteudo=5ZkvIZt10mQ%3D). CNPJ and invoice keys are strings. For the access key, apply ASCII minus 48 before the MOC modulo-11 calculation.
- [Receita Federal RTC calendar](https://www.gov.br/receitafederal/pt-br/acesso-a-informacao/acoes-e-programas/reforma-tributaria-do-consumo/orientacoes-da-reforma-tributaria/cronograma), [technical notes](https://www.nfe.fazenda.gov.br/portal/listaConteudo.aspx?AspxAutoDetectCookieSupport=1&tipoConteudo=04BIflQt1aY%3D), [official schema packages](https://www.nfe.fazenda.gov.br/portal/listaConteudo.aspx?AspxAutoDetectCookieSupport=1&tipoConteudo=BMPFMBoln3w%3D). Track legal obligations, rule activation, and schema availability independently. The indexed list showed 010g v1.03 dated 26 October 2026 and other earlier packages and event bundles in use. This checkout does not vendor them. Pin exact official archives and fingerprints when adding XML validation for a given operation.

## Routing catalog

The six operation URLs in each catalog row were extracted from the official
[model 55](https://dfe-portal.svrs.rs.gov.br/NFE/Servicos) and
[model 65](https://dfe-portal.svrs.rs.gov.br/NFCE/Servicos) directories, plus the
[MG NFC-e table](https://portalsped.fazenda.mg.gov.br/spedmg/nfce/web-services/).
The catalog records the URLs separately for production and homologation.
The regular model 55 delegation follows the
[NF-e national directory](https://www.nfe.fazenda.gov.br/portal/WebServices.aspx?AspxAutoDetectCookieSupport=1&wsdl=).
Individual state technical evidence is strongest where the table links to a
dedicated guide. A general portal entry still requires local-rule review.

| UF | NF-e | NFC-e | State source or evidence |
| --- | --- | --- | --- |
| AC | SVRS | SVRS | [DF-e portal](https://dfe.sefaz.ac.gov.br/) |
| AL | SVRS | SVRS | [NFC-e notices](https://www.sefaz.al.gov.br/aviso-nfc-e) |
| AP | SVRS | SVRS | [SEFAZ service portal](https://sefaz.portal.ap.gov.br/detalhe?id=9) |
| AM | AM | AM | [NFC-e web services](https://portalnfce.sefaz.am.gov.br/desenvolvedor/enderecos-webservices/). Compare older developer endpoints with the current 4.00 directory. |
| BA | BA | SVRS | [NF-e guidance](https://www.sefaz.ba.gov.br/inspetoria-eletronica/icms/documentos-fiscais/nota-fiscal-eletronica/) and [NFC-e 4.00 endpoints](https://www.sefaz.ba.gov.br/inspetoria-eletronica/icms/documentos-fiscais/nota-fiscal-de-consumidor-eletronica/) |
| CE | SVRS | SVRS | [NFC-e and MFE transition](https://sefazlegis.sefaz.ce.gov.br/api/openFile?id=0c68bdf7-ac43-457b-b25b-69b9cb500362) and [payment integration rules](https://sefazlegis.sefaz.ce.gov.br/api/openFile?id=a573ebfe-6908-43cc-9269-75f4cecdc3a3). |
| DF | SVRS | SVRS | [Receita service portal](https://receita.fazenda.df.gov.br/) |
| ES | SVRS | SVRS | [Web services](https://sefaz.es.gov.br/url-dos-web-services) and [QR guidance](https://sefaz.es.gov.br/qr-code). Some tables retain legacy versions. |
| GO | GO | GO | [NFC-e onboarding](https://goias.gov.br/economia/nfc-e-nota-fiscal-do-consumidor-eletronica/) and [2025 QR URL change](https://www.nfe.fazenda.gov.br/PORTAl/exibirArquivo.aspx?AspxAutoDetectCookieSupport=1&conteudo=VPJWnW2ypos%3D), which supersedes older endpoint guidance. |
| MA | SVAN | SVRS | [SEFAZ](http://www.sefaz.ma.gov.br/) and [official SVRS agreement](https://pesquisa.in.gov.br/imprensa/servlet/INPDFViewer?captchafield=firstAccess&data=08%2F07%2F2025&jornal=515&pagina=49). One authorizer per model. |
| MG | MG | MG | [55](https://portalsped.fazenda.mg.gov.br/spedmg/nfe/webservices/) and [65](https://portalsped.fazenda.mg.gov.br/spedmg/nfce/web-services/). Model 65 publishes separate key-query URLs by environment and the same QR URL. |
| MS | MS | MS | [NF-e](https://www.sefaz.ms.gov.br/documentos-fiscais-eletronicos/nf-e/) and [NFC-e](https://www.sefaz.ms.gov.br/documentos-fiscais-eletronicos/nfc-e/) |
| MT | MT | MT | [NFC-e portal](https://www.sefaz.mt.gov.br/portal/nfce/) |
| PA | SVRS | SVRS | [SEFA](http://www.sefa.pa.gov.br/) |
| PB | SVRS | SVRS | [NFC-e portal](https://www.sefaz.pb.gov.br/info/notas-fiscais/nfc-e) and [QR URL change](https://portal.sefaz.pb.gov.br/announcements/14612-sefaz-pb-comunica-endereco-unico-para-inclusao-de-codigo-do-qr-code-da-nota-fiscal-eletronica-ao-consumidor-nfc-e-2). |
| PE | PE | SVRS | [NF-e endpoints](https://www.sefaz.pe.gov.br/Servicos/nota-fiscal-eletronica/Paginas/url-web-services-prod-homolog.aspx), [NFC-e endpoints](https://www.sefaz.pe.gov.br/Servicos/Nota-Fiscal-de-Consumidor-Eletronica/Paginas/Webservices-Producao-e-Homologacao.aspx) and [credentialing and CSC](https://www.sefaz.pe.gov.br/Servicos/Nota-Fiscal-de-Consumidor-Eletronica/Paginas/Credenciamento-de-Contribuintes.aspx). |
| PI | SVRS | SVRS | [SEFAZ](http://www.sefaz.pi.gov.br/) |
| PR | PR | PR | [NFC-e endpoints](https://sped.fazenda.pr.gov.br/NFCe/Pagina/Web-Services-NFC-e), [QR](https://sped.fazenda.pr.gov.br/NFCe/Pagina/QR-Code) and [CSC](https://sped.fazenda.pr.gov.br/NFCe/Pagina/Codigo-de-Seguranca-do-Contribuinte-CSC). Check CSRT separately when implementing the technical-responsibility group. |
| RJ | SVRS | SVRS | [NFC-e guidance and transaction limits](https://portal.fazenda.rj.gov.br/dfe/wp-content/uploads/sites/17/2023/01/DF-e_NFC-e.pdf) |
| RN | SVRS | SVRS | [NFC-e guidance](https://www.sefaz.rn.gov.br/postagem/nfce/) |
| RO | SVRS | SVRS | [NFC-e technical portal](https://nfce.sefin.ro.gov.br/docTecnica.jsp) |
| RR | SVRS | SVRS | [State NFC-e consultation](https://portalweb.sefaz.rr.gov.br/nfce/servlet/wp_consulta_nfce) |
| RS | RS | RS | [State NFC-e consultation](https://www.sefaz.rs.gov.br/NFE/NFE-NFC.ASPX). RS issuer endpoints and SVRS delegate endpoints differ. |
| SC | SVRS | SVRS | [NFC-e web services and consultation URLs](https://www.sef.sc.gov.br/api-portal/Documento/Ver/1398) |
| SE | SVRS | SVRS | [State FAQ](https://www.sefaz.se.gov.br/SitePages/faq.aspx) |
| SP | SP | SP | [NF-e web services](https://portal.fazenda.sp.gov.br/servicos/nfe/Paginas/URL-WEBSERVICES.aspx), [NFC-e portal](https://portal.fazenda.sp.gov.br/servicos/nfce/) and [NFC-e regulation](https://legislacao.fazenda.sp.gov.br/Paginas/Portaria-SRE-40-de-2024.aspx). |
| TO | SVRS | SVRS | [State taxpayer services](https://portal.sefaz.to.gov.br/contribuinte) |

## Before enabling issuance for a UF and model

1. Verify the authority and the specific WSDL operations in each environment.
   Cadastro, event distribution and contingency have separate routing. A
   regular authorization endpoint does not establish those routes.
2. Establish issuer and establishment eligibility (CNPJ/CPF as applicable,
   IE, CRT, credentials, certificate trust) and the accountant-approved
   transaction profiles. Keep tax data explicit.
3. For model 65 confirm both public consultation URLs, accepted QR
   version in each environment, credentials required by that version, and
   contingency procedure. The [national QR v3 technical note](https://www.nfe.fazenda.gov.br/PORTal/exibirArquivo.aspx?AspxAutoDetectCookieSupport=1&conteudo=NvuzQGYd6E8%3D)
   specifies a path without CSC. Older state onboarding often describes v2;
   verify state rollout. For model 55 verify DANFE and SEFAZ contingency rules.
4. With a credentialed test issuer, verify status, successful authorization,
   deliberate rejection, lost-response recovery, correct XML/protocol pairing,
   applicable events and consultation of the authorized document.
5. Record proof for each of the 54 UF/model pairs before marking it
   homologated. Presently no pair has live acceptance evidence in this repo.
