# Making images and video

Every business in the engine can use this. No key is needed: both run through the owner's Higgsfield account, which is connected to the agents' sessions as the `Higgsfield` connector. Its catalogue includes OpenAI's ChatGPT image models.

## Which tool
Prices are quotes read on 22 Dec 2026. Quote again before a batch, because they change.

| Need | Call | Credits |
|---|---|---|
| Draft image | `generate_image`, model `gpt_image_2_6_flare`, quality low, 1k | 0.75 |
| Final image | `generate_image`, model `gpt_image_2_6`, quality high, 2k | 2 |
| Draft video, 5 s | `generate_video`, model `seedance_2_5`, `draft: true`, 480p | 15 |
| Final video, 5 s, 720p | `generate_video`, model `auto` | 35 |
| Final video, 5 s, 1080p | `generate_video`, model `auto` | 80 |
| Final video, 5 s, 1080p, cheaper (checked 26 Dec 2026, good for slow shots without faces) | `generate_video`, model `magi_2`, with a finished image as `start_image` | 12.5 |
| Narrator, about 2 minutes | `generate_audio`: `elevenlabs_v4` (English), `seed_audio_1_5` (Spanish) | quote first |

A credit costs about 0.06 EUR when bought as the 500 pack (30 EUR). So a final image is about 0.12 EUR and a 5-second video 0.75 to 5 EUR.

## Steps
1. Write the brief: where it will be used, size, style, and what the page says around it. The business's design system sets the picture style, so a set of images shares one style paragraph.
2. Check `balance`, then quote with `estimate_image_cost` or `estimate_video_cost`.
3. Make one image first and look at it. Make the rest of the set only when that one is right. For video, make a draft first, or animate an approved image.
4. Wait with `jobs_wait`, download the file, and look at it at full size. Reject wrong hands, garbled text and faces that drift between images.
5. Shrink it for the web (WebP, no larger than the page shows it), store it in the product, and write alt text. Do not link to Higgsfield's address from a live page.
6. Add a line to `businesses/<name>/media-log.md`: date, file, model, prompt, credits.
7. The designer passes it before it goes live, like any other page change.

Downloads come from `d8j0ntlcm91z4.cloudfront.net`. The owner allowed that address for cloud sessions on 22 Dec 2026.

## Limits
- Use only credits already in the account. Never buy credits, turn on auto-refill or change the plan: that is a spend request (`CLAUDE.md`, rule 3).
- Default limit: 150 credits a month per business (about 9 EUR). Going over it needs the owner.
- The owner uses the same account for other work. Stop when the balance falls to 500 credits and tell the coordinator.
- Count credits used as a cost of the business, at 0.06 EUR each.

## Rules
- Never put customer data, customer photos, keys or private plans in a prompt or an upload. Higgsfield's help page says content from non-Enterprise accounts can be used for training.
- No real people, living or dead, and no lookalikes. No other company's characters, logos or artwork, and no "in the style of" a named living artist.
- Never show a made picture as a real customer, a real place, a real result or a real photo of the product. Label AI-made content where the law or the platform asks for it.
- Commercial use is allowed. The help page says the user owns the outputs, that this does not depend on the plan, and that outputs are not guaranteed to be exclusive: https://higgsfield.ai/creator-hub/help-center/account/who-owns-my-generations-and-can-i-use-them-commercially (read 22 Dec 2026; it summarises the terms, which were not read in full).

## When a direct OpenAI key is needed
Only when a live product must make images by itself for its users, with no agent present. That is billed by OpenAI separately from a ChatGPT subscription, so it needs a spend request with a monthly cap. The owner creates the key and pastes it into the product's Vercel environment settings as `OPENAI_API_KEY`. It never goes in a chat, a task or this repository.
