# Being found by Google and AI assistants

Do this when the site opens, not weeks later. Google may need days or weeks to list a new site, so the clock should start early. It costs nothing.

## Once, at launch
| Step | Role | Proof |
|---|---|---|
| Search Google for `site:<domain>`. No result means Google does not list the site | marketer | Written in `businesses/<name>/search.md` |
| Collect the words people type: Google's suggestions and the first page of results, per language and country. Suggestions show that people ask, not how many | marketer | Same file |
| Every page in every language has its own address. A language kept only in a cookie does not exist for a search engine | builder | The other language opens in a browser without cookies |
| Site map, robots file, one clear title and description per page, language links, product name and price in the page data | builder | Google's Rich Results Test reads a live page. It fetches with Google's own reader, so it also proves the host lets Google in |
| Private pages say `noindex` by header. Never list them in the robots file, which is public | builder | Header seen |
| One useful guide per language for people who do not know us yet | marketer | Tester checks that every sentence is true |
| Search Console, in the business's own Google account | builder prepares, owner says yes | Site map accepted |
| Bing told when texts change (IndexNow) | builder | The call is accepted |

Working code: app repository, `src/lib/shop-paths.ts`, `src/proxy.ts`, `src/lib/seo.ts`, `src/app/sitemap.ts`, `src/lib/indexnow.ts`.

## About "AI search"
Google says its AI answers need no special files or markup, only normal search work ([guide, updated 2 Dec 2026](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide)). Assistants can quote a page only if they can read it. What helps: plain answers near the top, true numbers, and other sites that mention the business. Do not buy "AI visibility" tricks and do not mass-produce pages: Google treats that as spam.

## Every month
1. Search Console: which searches showed us, which brought visits. Write the next guide only for a real search that we answer badly. At most one or two a month.
2. Ask the same five questions in Google and one AI assistant, and note who is named.
3. Ask for honest mentions: reviews from real buyers, listings, local press. Never invent or buy them.
