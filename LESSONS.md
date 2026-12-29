# Lessons

Every mistake that cost time or money is recorded here once, with the rule that prevents it. Rules that apply to everyone are also written into `CLAUDE.md`; rules for one role go into that role's file under `agents/`. Read this file before starting an idea search, a build, or a launch.

How to add a lesson: date, what happened, why it happened (the real cause, not the symptom), the rule, and where the rule now lives. Add it in the same pull request as the fix. Do not delete old lessons.

## 15 Dec 2026: built for a market that was already served

**What happened.** The scout scored "niche tender alerts" 88 of 100. The owner approved it. About five hours of build work followed (fetch code, database, storage, data terms). Only then did competitor checks show Spain had free alert apps and paid ones from 9 EUR a month, and the owner found El Vínculo, which covers 35 countries with AI analysis, a free plan with email alerts and a 39 EUR tier. The idea was dropped.

**Why it happened.**
1. Competitor research was a scored line, not a gate. A weak check could be outvoted by other scores.
2. The price-gap claim used prices from one country (UK) and was applied to another (Spain). Nobody checked the launch market itself.
3. Searches were in English. Local competitors only appear in local-language searches.
4. The official free source was never tested as a competitor. TED and national portals send free email alerts themselves.
5. Free plans of paid products were not looked at. A rival's free plan did what our paid product would do.
6. Competitor comparison pages written by a vendor (Jorpex) were used as the main source. They leave out rivals.
7. Building started before the competitor check was finished, and the launch country was changed to rescue the idea when it should have been re-scored from zero.
8. The search looked for "tender alerts". The real rivals sell a wider product (a full bidding platform) that includes ours as one feature.

**Rules.**
- Competitor deep dive is a gate that must pass before the owner sees an idea. See `agents/scout.md`, "Competitor gate".
- No build task starts until the gate file exists in the business folder and the tester has challenged it. See `CLAUDE.md`, "Before anything is built".
- When new evidence breaks the reason an idea was chosen, stop and re-score it. Do not change country, trade or price to keep it alive without re-running the gate. See `CLAUDE.md`.
- A claim in a document shown to the owner must be true for the exact market it is made about, with a link. See `CLAUDE.md`.

## 15 Dec 2026: a fixed competitor count is the wrong test

**What happened.** The first version of the competitor gate required at least 10 rivals and dropped ideas with fewer than 3 paid rivals. The owner pointed out that good ideas may have few or no rivals.

**Why it happened.** The rule was written to stop a shallow search, and a number was used as a stand-in for thoroughness.

**Rule.** Measure the search, not the count: keep searching until three different searches in a row find nothing new, and record every search. With few paid rivals, show other proof that people pay for the problem. See `agents/scout.md`, "Competitor gate", point 4.

## 15 Dec 2026: the scout passed an idea whose rivals it had not found

**What happened.** The scout passed "Many Murders" (phone-run murder mystery dinner) after nine searches, saying the only phone-run rival of note was one native app. The tester's first search found seven or more browser-based products doing the same thing in English, two of them free. Nothing had been built, so the cost was a few hours and one wrong "promising" message to the owner.

**Why it happened.**
1. The scout searched by product category and in the app stores ("murder mystery app", "murder mystery game phone"). The rivals are web apps that are not in any app store and describe themselves by the benefit ("no printing", "everyone plays from their phone").
2. The scout wrote the "reason to choose us" sentence but never searched for that sentence. Rivals with the same reason use the same words.
3. Three searches in a row finding nothing new was treated as proof, although the three were variations of the same kind of search.
4. The rivals were months old. Searches that favour established pages do not show them.

**Rules.**
- Search for your own selling sentence. Take the "reason to choose us" and search it as a customer would phrase it, in several wordings, before the gate can pass. See `agents/scout.md`, "Competitor gate", point 8.
- The three searches that end the hunt must be of three different kinds (category, benefit, and place such as stores or directories). See `agents/scout.md`, point 4.
- For software ideas, always search for web apps as well as app-store apps, and run at least one search limited to the last 12 months. See `agents/scout.md`, point 7.
- The tester's challenge is not optional and comes before any word such as "passed" or "promising" reaches the owner. See `agents/coordinator.md`.


## 16 Dec 2026: the scout named the main rival but did not read what it does

**What happened.** The scout's Velping search named hacesfalta.org as the strongest rival in Spain, from a news article about its new app, and wrote that nothing in Spain lets volunteers rate NGOs. The tester found hacesfalta's own guide: volunteers who took part already rate NGOs from 1 to 5 there. Nothing had been built or told to the owner; the cost was one wrong claim in a file for an hour.

**Why it happened.** The rival was judged from a press article. Its own site and help pages were never opened, so a feature the press did not mention was reported as missing from the whole country.

**Rule.** For the strongest rival in the launch market, open the rival's own site, help or guide pages and list its features before writing that any feature "does not exist". A news article about a rival is a lead, never a feature list. See `agents/scout.md`, "Competitor gate", point 5.

## 23 Dec 2026: free rivals were missed because they use another word

**What happened.** The scout searched for a Spanish "periódico" (newspaper) for care homes and found no rival. The tester found free weekly material doing the same job, and a 9.95 EUR centre licence. The rivals call it "fichas" and "imprimibles". The scout had seen two of the free sites and set them aside because the format differed. Nothing was built or told to the owner; the cost was under an hour.

**Why it happened.** The scout compared formats and not the job. The buyer needs a group session ready for tomorrow, and does not mind whether it is a newspaper or a worksheet.

**Rule.** Write the customer's job in one sentence without naming the product, then search for everything that does that job, free material first. A different format is not a gap. See `agents/scout.md`, "Competitor gate", point 3.

## 23 Dec 2026: the gate rejected everything, including businesses that sell

**What happened.** Three idea searches listed 46 ideas and passed none. The owner said that could not be right. The review found that 37 were rejected because a rival or a free option existed, and that several were never checked at all.

**Why it happened.** After the tender alerts mistake, every new lesson added a reason to reject and none asked what the gate would wrongly reject. Nobody tried the rules on a business that is known to sell. The engine also turned the owner's example of a high yield, 4 times cost, into a pass mark.

**Rule.** A rival is a warning. Keep an idea when people pay, a badly served group can be named, and that group can be reached. A small paid test decides. When a rule rejects every candidate in two searches running, test the rule on two businesses known to sell before searching again. See `agents/scout.md`, "Competitor gate", and `CLAUDE.md`, "Budget".

## 23 Dec 2026: three "send us a file, get a file back" ideas all broke in one check

**What happened.** The wide search chose craft pattern translation, choir practice tracks and old family letters. The tester broke all three within minutes: each was already sold, with the same promise, for a fraction of our price. Nothing was built or spent; the cost was about an hour.

**Why it happened.** All three were jobs where AI turns one file into another. Anyone can build that, and many did in 2026. The scout saw human sellers charging well and took the price difference for a gap, before searching for the AI version of the same promise.

**Rule.** When the product is "send a file, get a better file back", search for the AI version of the promise first, and open the cheapest one. Keep the idea only if we hold something a rival cannot build in a week: content that already exists, a working product, a permission, or a person's checking. See `agents/scout.md`, "Method", step 0.

## 23 Dec 2026: a preview changed the live game

**What happened.** Building a preview of the Many Murders big night wrote four reworded lines into the live Blackwood game before the owner had approved the change. No game was running and the new lines are harmless, but a half-finished text would have reached guests the same way.

**Why it happened.** Every build loads the game texts into the database, and previews use the live database. The builder knew both facts and checked only after the build.

**Rule.** A preview never writes to live data. Before the first push of a branch, check what the build itself writes and where. The build script of the app now skips previews. See `agents/builder.md`.

## 26 Dec 2026: the owner approved a price that could not be bought

**What happened.** The owner was asked to approve $5 of AI credit and said yes. The payment page sells $10 at least, so the owner had to be asked again. The owner was also told the purchase would keep two businesses' money apart, when it went on the other business's bill.

**Why it happened.** The price came from an automatic quote, not from the page where the owner pays. Nobody checked whose account and whose details the bill carries.

**Rule.** Before a spend request, open the real payment page up to the last step and read the smallest amount, the total with tax, and the name on the bill. Put all three in the request. See `agents/finance.md`.

## 26 Dec 2026: the launch was discovered one step at a time

**What happened.** Many Murders needed a domain, a business email, legal pages, seller details, receipts, a live payment account, four channels, automatic answers, counting and a marketing engine. None of it was in the engine's rules, so each part was found when the one before it was finished, and the owner was asked for something new many times a day for five days.

**Why it happened.** The process described choosing, building, testing and designing a product, and stopped there. Nobody had written down what a business needs besides its product, or which steps only the owner can do.

**Rule.** `LAUNCH.md` lists the stages, their order, the owner-only steps and the proof for each. The coordinator plans all of it on the day building is approved. See `CLAUDE.md`, "From approved idea to launch".

## 26 Dec 2026: accounts landed with the wrong owner

**What happened.** The owner runs Many Murders personally, but the domain was bought in a company account, the AI credit went on a company bill, and the Instagram account was created from inside a company login, so it had no password of its own and agents could not sign in for half a day.

**Why it happened.** Who the seller is was decided after the first accounts were opened, and accounts were opened wherever the owner happened to be signed in.

**Rule.** Decide the seller first. Keep `businesses/<name>/accounts.md`. Every account is created for the business itself, with its own password. See `LAUNCH.md` stages 1 and 8, `agents/coordinator.md`, `agents/finance.md`.

## 26 Dec 2026: the checkout could give the product away

**What happened.** On the public site, a missing or refused payment key made the checkout fall back to the demo path, which marks a purchase as paid without payment. It was found and fixed before real sales.

**Why it happened.** The demo path was built for testing and stayed the default when the key was absent.

**Rule.** Money fails closed, and the tester tries the checkout with no key, a refused key and a live key without permission. See `CLAUDE.md`, `agents/builder.md`, `agents/tester.md`.

## 26 Dec 2026: a channel was connected with too few permissions

**What happened.** Twice a connected channel could not do its next job. The WhatsApp machine user could receive but not send until it had full access to the messaging account. The Instagram sign-in allowed answering but not publishing or reading results, so the owner had to sign in again.

**Why it happened.** Each connection asked only for what the task of the day needed.

**Rule.** At the first connection, ask for every permission the plan will need and read them back. Proof of a channel is a real message in and a real reply out. See `agents/builder.md`, `LAUNCH.md` stage 8.

## 26 Dec 2026: "built" was reported before it was proven

**What happened.** Several parts were reported as ready and then failed on first real use: replies refused by the platform, a redeploy that had not taken a saved setting, a site said to need a sign-in that was in fact public, an answer that greeted twice.

**Why it happened.** Merged code and settings pages were taken as proof.

**Rule.** Done means proven by one real use. Until then say "built, not proven". See `CLAUDE.md`, `agents/tester.md`.

## 26 Dec 2026: the shop was open and Google could not see half of it

**What happened.** Many Murders took real payments, but Google listed none of its pages. The Spanish shop had no address of its own, so no search engine could ever have found it.

**Why it happened.** Language was kept in a cookie, which is fine for people and invisible to search engines. Search was planned for "later".

**Rule.** Each language gets its own address from the first day, and search is set up when the domain opens. See `marketing/SEARCH.md`, `agents/builder.md`, `LAUNCH.md`.

## 27 Dec 2026: a wrong word in a finished-looking film

**What happened.** The English version of a comedy film said "Is that his swatch?" instead of "watch". The agents said they could not hear sound, and the owner found it in the second English cut.

**Why it happened.** The clip was changed from Spanish to English, and an "s" from "suyo" stayed behind. Pictures and subtitles were checked, the spoken words were not, although a free check was possible.

**Rule.** Compare the words heard with the script on every cut with new speech. `marketing/hear.py` does it: tried afterwards on the same cuts, it wrote "swatch" for the faulty one and "watch" for the corrected one. See `MEDIA.md`, `agents/tester.md`.

## 27 Dec 2026: the film was ready and the advert was not

**What happened.** Both films were finished and the owner wanted followers "right now". Only then did we bring the owner the ad account's billing details and card and the approval tap. The link between the Instagram account and the Facebook page was still missing too.

**Why it happened.** The missing card and link were found the evening before, but nobody turned them into steps to do while the film was being made.

**Rule.** Prepare the ad account, billing and page connection when the storyboard is chosen. See `marketing/PLAYBOOK.md`, "Before promoting a post".

## 27 Dec 2026: the price of the film kept growing

**What happened.** The owner was told about 30 euros, then 42 for one language or 59 for both. In the end the film used about 2,300 credits, cashback included.

**Why it happened.** The first price was by total seconds. It left out the shortest clip a model sells, separate shots for the jokes, retakes, the second language on camera and the step up to 1080p.

**Rule.** Quote by shot, with retakes, every language and the final quality, before the owner is told a price. See `MEDIA.md`, "Films with acting and speech".

## 29 Dec 2026: a whole film was made before one shot was proven to look real

**What happened.** The owner asked for a film that looks real. We filmed all 17 shots of a 59-second rough cut for 113 credits. The owner refused it: in the opening the cake moved at a different speed from the hand, and it was not clear that two games were being compared.

**Why it happened.** The opening was the riskiest shot, and it was made together with all the others. The people who made the film knew it was a comparison, so nobody asked whether a stranger would see it.

**Rule.** Film the hardest shot alone and show it before the rest. Label a comparison on screen, and explain one thing per film. See `MEDIA.md`, "Films that must look real".
