# Data sources and reuse terms

Checked 15 December 2026. Re-check every six months or when a source changes its legal page.

## TED (EU tenders): cleared for use
- Source: https://ted.europa.eu/en/legal-notice (copy dated 9 Oct 2026).
- Procurement notices fall under the Commission's reuse policy. The page says they "can be freely reused, for commercial or non-commercial purposes".
- TED's own editorial content is CC BY 4.0: credit required, changes indicated. We do not copy editorial content.
- Not allowed without consent: TED and SIMAP logos. Do not use them.
- Our practice: every tender shows "Fuente: TED (Tenders Electronic Daily), Unión Europea" with a link to the official notice. Summaries are labelled as our own summaries, not official text.
- API: no sign-in. No rate limit is published. We keep under one request a second and retry empty replies.

## Spain's national platform (PLACSP): format known, terms NOT yet cleared
- Dataset page: https://datos.gob.es/es/catalogo/e05250001-licitaciones-publicadas-en-los-perfiles-del-contratante-ubicados-en-la-plataforma-de-contratacion-del-sector-publico-excluyendo-los-contratos-menores
- Free ("Gratuita"), updated daily.
- Feed: Atom (RFC 4287) with CODICE tender data, paged per RFC 5005, newest first:
  https://contrataciondelsectorpublico.gob.es/sindicacion/sindicacion_643/licitacionesPerfilesContratanteCompleto3.atom
- Several entries can share one id; the newest `updated` wins. Deletions arrive as `at:deleted-entry`.
- Reliability: users reported feed stalls in late 2026; the Ministry said on 11 Dec 2026 that it was fixed. Monitor freshness daily.
- Conditions of use point to https://www.hacienda.gob.es/es-ES/Paginas/Avisolegal.aspx, which has NOT been read yet. Do not ingest this source until that page is read and recorded here.
- The cloud environment does not allow `contrataciondelsectorpublico.gob.es` yet. Allowing it needs the owner's approval prompt.

## UK Find a Tender: for a later launch
- Notice data is under the Open Government Licence v3.0 per https://www.find-tender.service.gov.uk/Developer/Documentation. The licence text itself has not been read yet.
