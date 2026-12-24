# Many Murders design system

- Owner's copy, with every sample, photograph and logo file: https://claude.ai/artifact/8JCKRiV7zhEqdzBm2GwqHF (private to the owner)
- Built 22 Dec 2026 from the logo pack the owner supplied. The owner saw it the same day and said "thats great".
- The live app uses this system on every page since 22 Dec 2026 (social-game-platform PR 27).
- `tokens.json` holds the values, `tokens.css` the same values as CSS variables, and `components.css` the parts (classes starting `mm-`). Load `tokens.css` first. All fonts are free, under the SIL Open Font Licence. Set `data-theme` on the page: `house`, `day`, `blackwood`, `omerta` or `midnight`.

Everything between the lines is the brand book as it stands in the owner's copy.

---

Many Murders sells murder mystery dinners that run from the guests' phones. One person buys a game, invites six to eight friends, and everyone plays a character for an evening. The company should feel like the poster outside a cinema showing a crime film: black, one loud yellow, and very good-looking suspects. The games should feel like the film.

## The one idea: the company shouts, the game whispers

There are two voices and they never speak at once.

| | The company | Inside a game |
| --- | --- | --- |
| Where | Home page, shop, checkout, host dashboard, emails, posts, ads | Invitation, character page, clues, the reveal |
| Theme | `house`, or `day` on white | `blackwood`, `omerta`, `midnight` |
| Ground | `black` | The dark of that room |
| Main button | `yellow` with `black` words | Ivory |
| Headlines | `poster-1` to `title-2`, League Gothic, capitals | `world-1` to `world-line`, Libre Caslon, sentence case |
| Corners | `radius-cut` | `radius-card` |
| Logo | Yellow mark, top left | White logo, small, at the foot |

Set the theme once with `data-theme` on the page and every component follows. The name of a game is always in Caslon, even in the shop.

## Logo

- Start every company page with the MM mark, 56px wide. Use the full logo once: footer, poster, receipt.
- Yellow on black first, black on yellow for posters, black on white for print, white inside a game.
- Clear space on all sides: one outer leg of the M. Smallest sizes: `logo-min` and `mark-min`.
- The dagger is a hole in the logo. Never fill it, and never make it drip.

## Colour

- `black` is the room, `white` is the voice, `yellow` is the finger pointing. On a screen, yellow is the mark, one headline or one panel, one button, and the price. If two things on a screen are competing in yellow, one of them is wrong.
- A page may be mostly yellow once: a poster, a splash screen, one post in every five or six.
- Yellow never carries words on white. On white pages use `black`, and `action` turns black with yellow letters.
- `ink`, `ink-dim` and `ink-faint` are the only text colours. Nothing is fainter than `ink-faint`.
- `alert` is the only state colour and always comes with words. Yes, waiting and no are shown by shape: see Status.
- `paper` and `seal` belong to clues and appear nowhere else.
- Never use gradients, glows, gold effects or purple.

## Type

- **League Gothic** is the closest free relative of the lettering in the logo. Capitals only, six words at most, `title-2` or larger. Never for a paragraph or a button.
- **Figtree** does the reading and all the controls, in sentence case.
- **Libre Caslon** tells the story: game titles, character names, invitations.
- **Courier Prime** types the clues, only on `paper`.
- On a computer a page opens with `poster-1`, on a phone with `poster-2`. Capitals keep their accents in Spanish: ¿QUIÉN HA SIDO?
- Nothing is smaller than 13px.

## Shapes and space

- Straight lines and square corners, taken from the logo. Only the wax seal and the ring of a choice are round.
- Four signatures come from the logo: the mark itself, the cut edge (CutEdge), the dagger rule (DaggerRule) and the line-up (LineUp). Use at most two of them on one page.
- Phone first: `space-4` side margin, `space-12` between sections. On a computer the content is at most 1120px wide, with `space-16` side margins and `space-24` between sections.
- Text columns stop at 34em. Everything a thumb presses is at least `tap` high.
- Separate things with space first, then a `line`. Shadows are only for clue sheets.

## Photographs

- Characters are always full-length photographs, hair to shoes, in the right period, in the room of their game. They are glamorous, confident and a little dangerous, fully clothed, and someone a guest would love to be for a night.
- Never crop a character, tint them, cut them out, or lay words over them. Guests use these pictures to choose a costume.
- Rooms are shown empty, lit by lamps and candles, waiting for people. Words may sit on the dark lower part of a room.
- No blood, no bodies, no weapons beyond the dagger in the logo. The fun is in who, not how.
- Shop cards and game pages show square pictures that can be swiped: the room with the whole cast, the characters two by two, then the menu. In a group picture nobody may stand out as guilty: no brooding, no weapon, no meaningful prop.
- The people in our photos are invented. Never present them as customers.

## Voice

We sound like a very good host with a dark sense of humour: brief, dry, sure of the plan. We tease the guests, never the reader. We explain the practical things plainly.

| Say | Not |
| --- | --- |
| One of your friends did it. | An unforgettable immersive experience! |
| Bring wine and an alibi. | Prepare for a thrilling night of mystery |
| You host. You play too. | Our innovative platform empowers hosts |
| Nothing was charged. Please try again. | Oops! The payment got murdered |

- Headlines accuse, ask or invite. Body text explains. Buttons act.
- Short sentences. No exclamation marks, no emoji on our pages, no "immersive", no "experience" in a headline.
- Joke in headlines and never in errors, prices, privacy or anything about a guest who said no.
- Never give away or hint at the solution, not even in a caption or a picture's file name.
- Only true things: no invented reviews, player numbers or countdowns.

### En español

El español se escribe, no se traduce. Tuteamos siempre, con la misma sequedad.

| Inglés | Español |
| --- | --- |
| One of your friends did it | Ha sido uno de tus amigos |
| One of them did it | Ha sido uno de ellos |
| Who did it? | ¿Quién ha sido? |
| Bring wine and an alibi | Trae vino y una coartada |
| Choose tonight's murder | Elige el crimen de esta noche |
| You host. You play too. | Tú invitas. Tú también juegas. |

- Prices: 29.99 € in English, 29,99 € in Spanish. Hours: 21:00 in both.
- Months and days in lower case: sábado 16 de enero.

## Movement

A new block may rise 12px and fade in over 0.4 seconds, once (`mm-rise`). Colour changes on buttons take 0.15 seconds. A seal may break. Nothing loops, bounces or slides by itself, and with reduced motion on nothing moves at all.

## Icons

We have no icon set, on purpose. Use words. The only drawn symbols are the dagger, the three Status shapes and the language names. If a control truly needs a symbol, such as a cross to close, draw it square-ended with a 2px line in the text colour, and give it a spoken label.

## Adding a new game

1. Photograph its empty room and its cast in the same light.
2. Add a theme with the same colour names as `blackwood`: a very dark `ground` taken from the room, and one metal or lamp colour as `accent`.
3. Check `ink-faint` reaches 4.5:1 and `line-strong` 3:1 on that ground.
4. Change nothing else. The lettering, buttons and clue paper stay the same.

## Reaching everyone

- Every text colour here reaches at least 4.5:1 on the grounds its note names.
- Keyboard focus is a solid 2px `focus` ring with a 2px gap.
- No meaning by colour alone. Every photo that carries information has a description. Decorative line-ups have an empty one.
