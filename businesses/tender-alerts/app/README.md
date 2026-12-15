# Tender alerts app

- `niche.config.json`: the trade, country and language. Change the niche here, not in code.
- `src/ted.ts`: fetches and normalises notices from the EU's TED search API.
- `npm test`: unit tests (no network).
- `npm run fetch:sample`: live check against TED for the last 14 days. Behind a proxy, set `NODE_USE_ENV_PROXY=1`.

Known gaps:
- The estimated value is missing on most notices with the lot-level field alone. Try the procedure-level value field as a fallback.
- TED covers larger contracts only. Spain's national platform (smaller contracts) is not connected yet; its reuse terms must be checked first.
