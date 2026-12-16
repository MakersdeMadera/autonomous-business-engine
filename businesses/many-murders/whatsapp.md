# Many Murders: WhatsApp

Owner's direction, 16 Dec 2026: WhatsApp is a selling point and must be used "before and during a game to keep it moving and keep it simple". Private messages to each guest through the evening are required: clues, reminders, secrets, and checks on progress (has a guest shared a fact; is the table ready for the next course).

## Rules
1. WhatsApp is the tap on the shoulder. A guest looks at the phone for seconds and goes back to the table.
2. No secret ever goes into a group chat. Group messages carry no private link (enforced by tests in the app repository).
3. No secret is sent unasked. A lock screen shows message previews, so a clue arrives as "A sealed note for you" with an Open button and the text follows only after the tap.
4. The player's page stays the source of truth. A failed WhatsApp message must never break a game.
5. No lock-in: the WhatsApp account is settings only. The owner will test on a Made de Madera account and wants to move to its own number and account later.

## Part 1: the friends' own group chat (free, live)
Ordinary share links; the host sends from their own WhatsApp. App pull request 5.
- One safe link for the group (`/g/<event>?k=<key>`): a guest picks or types their name and lands on their own invitation. Replaces the old message that posted every guest's private link.
- Invitations in the story's voice, with host, date and place.
- One-tap host messages: reminder naming who is missing, reminder for the day, announcement at each act, nudge for unopened messages, nudge for missing accusations.

## Part 2: private messages from the game's number (built, switched off)
WhatsApp Cloud API. App pull request 6. Off until six settings exist.
- A guest taps "Get my clues on WhatsApp" and sends a ready-made message with their seat key.
- Each new note: sealed prompt, Open button, then the text. Opening marks it read on the page too.
- Important notes ask "Have you told them?" and the answer feeds the game's own "shared with the table" logic.
- When the game proposes moving on, the host is asked: move on, or five more minutes. After "five more minutes" the host is asked once more when the time is up (app pull request 11). Only the host's number can move the game on.
- Webhooks need a valid signature. A note opens only from the number connected to that seat. Numbers and message texts are not logged.

Tested end to end against a stand-in for the API (6 players, arrival to accusation, 46 messages). **Not yet tested against the real WhatsApp API.**

## Prices, Spain, 16 Dec 2026
From four Spanish provider pages that agree; Meta's own rate file could not be opened from the cloud. Per delivered message, before VAT.
- Replies within 24 hours of the guest's last message: first 1,000 a month per number free, then 0.0166 EUR (charged since 1 Oct 2026).
- Approved texts sent outside those 24 hours: 0.0166 EUR.
- Promotional messages: 0.0585 EUR.
- Messages from guests: free. No monthly fee.
- Source example: https://bluemarlinchat.com/guides/whatsapp-pricing . Meta's pages: https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing
- Estimate, not measured on a real game: 8 players is about 120 messages, so free for about 8 games a month, then about 2 EUR a game.
- Spend: proposed limit 20 EUR a month for the test. **Awaiting the owner's yes.**

## Setup (owner)
1. New phone number, on no phone's WhatsApp, added to the Made de Madera Meta business account, display name "Many Murders".
2. Meta app with the WhatsApp product and a permanent access token.
3. Vercel settings: `WHATSAPP_NUMBER`, `WHATSAPP_PHONE_NUMBER_ID`, `WHATSAPP_ACCESS_TOKEN`, `WHATSAPP_APP_SECRET`, `WHATSAPP_VERIFY_TOKEN` (optional `WHATSAPP_API_VERSION`). Never in a repository or a chat.
4. Site reachable without Vercel sign-in.
5. Webhook `https://<site>/api/whatsapp`, same verify word, subscribed to "messages".

## Known gaps
- Timed story beats fire only when someone opens a page or taps in WhatsApp. A scheduled heartbeat is needed for a table that lives in WhatsApp.
- Reminders days before the night need texts approved by Meta; none submitted yet.
- App functions run in a US region while the database is in Ireland.
- A game-created WhatsApp group was rejected: Meta requires the verified badge and allows 8 people at most (https://developers.facebook.com/documentation/business-messaging/whatsapp/groups/).

## Design review, 16 Dec 2026 (designer)
Looked at on phone size in Spanish and English: host dashboard, group link page, invitation, "you're in" page with the connect card, host controls during play, and every message text.

Changed (app pull request 9):
- The group invitation was below the guest list, so a host was led to add and invite guests one by one. It now comes first.
- Per-guest buttons wrapped onto two lines. Shortened.
- "Send tonight's reminder" was offered weeks before the evening. Now only from a day and a half before.

Passed: group link page (clear question, one action), connect card (says what happens and why), sealed-note wording, button labels within WhatsApp's 20 characters.

Not passed, still open:
- Spanish group messages use "vosotros" (tocad, decid, elegid). Right for Spain, wrong for Latin America. Needs a decision on the Spanish market before selling outside Spain.
- Nobody outside the team has read the Spanish texts. A native reader must do so before real customers.
- The whole flow has only been seen in a test browser, never on a real phone with real WhatsApp.

Fixed after the review (16 Dec, app pull request 10):
- The Spanish heading is "Tienes una invitación" and the group door asks "¿Quién eres?". Neither assumes the guest's gender.
- The link preview picture comes in the event's language.
- The bar at the bottom of the host dashboard is pinned only when the game can begin or has begun. Before that it sits at the end of the page.

## Design review of the rumours, dress code and result messages (16 Dec)

Reviewed in English and Spanish for all three games (app pull request 12).

Changed after the review (app pull request 13):
- The Spanish result message used singular verbs for two culprits. It now agrees ("Fueron", "Se salen").
- Awards took one line each. Now one line per winner.

Passed:
- No rumour names a culprit or uses a fact that is not on the game's public page. A test guards this.
- The new Spanish texts avoid "vosotros", so they read correctly in Spain and Latin America.
- No message carries a private link. The dress code uses the safe group link.
- Longest rumour is 194 characters, short enough to read at a glance.

Not passed, still open:
- The dashboard does not remember which rumours were sent.
- Nobody outside the team has read the Spanish texts.

Fixed after the review (16 Dec, app pull request 15):
- The result message ends with a link whose preview in WhatsApp is a result picture: who did it, how many saw it coming, the best detective. The link needs the group key and works only once the game is over. Not yet seen in real WhatsApp on a phone.

Fixed after the review (16 Dec, app pull request 14):
- The host dashboard shows each rumour's text and the dress code text in a folded section, each with its own send button, so the guest list is no longer pushed down.
- The result message names the best detective among the innocent players, so it no longer repeats the culprit. When nobody guessed right it says so.
