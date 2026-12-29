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
| Draft with acting and speech | `generate_video`, model `seedance_2_5`, `draft: true`, 480p | 3 a second |
| The same take finished in 1080p | same model with the draft's `draft_job_id` | 16 a second |
| One person talking to the camera, 720p | Muse Video 2.0, then enlarged with `upscale_video` (Topaz) | 1 a second, plus about 5 a clip |
| Short acted shot between people | Kling 4.5, draft then `draft_job_id` | about 1 a second for the draft, 2.5 to finish in 1080p |
| Same clip in another language | Seedance `video_edit` | 20 a second in 1080p |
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

## Films with acting and speech
Learnt on the first comedy film (Many Murders, 26 and 27 Dec 2026: 56 seconds, two languages). The working order, cheapest step first:

1. **Three or four storyboards**, each a different kind of idea, drawn as sketches at no cost, with the line and the seconds under every frame. The owner picks one and corrects the jokes there. Draw at least three openings for the chosen one, following `marketing/HOOKS.md`: something outrageous in the first three seconds, cut off before it is finished, and answered near the end (owner's rule, 29 Dec 2026).
2. **Price it by shot, with retakes and the second language.** Models have a shortest clip (4 seconds on Seedance), so a 2-second shot is paid as 4. A film over the monthly limit is its own spend request. Our first quote doubled because shots, language and quality were added later.
3. **Fix people in pictures, not in video.** One approved picture per person, and one of the group. Wrong proportions or a wrong seat are corrected in the picture for 2 credits. The owner may make these in ChatGPT, which costs no credits.
4. **One shot per laugh.** Make each line, look and reaction as its own clip and set the pauses in editing. A pause can then change by a fraction of a second without a new video.
5. **Rough cut from cheap drafts**, in one language, watched by the owner with sound. Repeat until the timing is right. Four to six cuts were normal.
6. **Try the key shot in two or three models**: same start picture, same instructions, side by side. The best model changes from shot to shot. Kling won one glass swap for less money; in another shot its glass floated with no hand, and in Gemini's version the glass vanished.
7. **Second language**: keep the silent shots, change only the clips where somebody speaks. Listen for sounds left over from the first language.
8. **Listen by machine**: `marketing/hear.py` writes down the words it hears. Compare them with the script in every language, on every cut with new speech. It does not judge tone, loudness or stray noises, so a person still listens once.
9. **Finish in 1080p only after the owner says the cut is right**, from the approved drafts, so the acting stays the same. Compare the finished film with the approved cut frame by frame.

Where the money went: about 2,300 credits, cashback included. Drafts, tests and pictures took about 730, finishing about 1,580. Nearly all the finishing was Seedance shots; enlarging the Muse shots took 15. So give each shot the cheapest model that can act it.

Watch for: hands on small objects, loose hair, group reactions that are all identical, and joins inside one performance (match framing, sharpness and movement on both sides).

Cashback and free upscales may work for one model or one size only, and expire. Read the terms, test with one small clip, and never plan a film around them.

## Films that must look real
Learnt on the realistic Many Murders films (29 Dec 2026). The first rough cut was refused because it looked AI-made.

1. **Test the hardest shot first.** One clip, shown to the owner before any other shot is filmed. If it does not look real, change the idea.
2. **Give the model a start picture only for a physical action** such as a throw. A forced end picture made the hand and the cake move at different speeds. Hand and object must move together.
3. **Plain, flat room light, neutral colour, clutter, people who are not posing.** Golden glow and a whole room pulling faces look made. The film stock comes from grain and colour in editing.
4. **Take the voice from another take if it is better.** Picture and sound of a line can come from two clips. When a clip only needs a new line, filming again from the same still worked where `video_edit` failed twice.
5. **One film explains one thing**, in about 20 seconds. A comparison needs a label on screen all the time, and the logo between the two sides so the change is not missed.
6. **On-screen text writes itself**, except in a phone shot. There the title is already standing and only one thing appears: the thing on the phone.
7. **Finish a draft from the draft itself.** For Seedance send the draft's job id, its own full prompt, the length, the shape and 1080p; without the prompt it is refused. Keep the draft's sound, because that is what the owner approved, and match the colours to the draft. Then compare the finished film with the approved cut: same length, same sound, no odd frames.
8. **While a cashback offer runs, send jobs in small groups.** Pay one or two with credits, wait for the cashback, and let it pay for the next ones. This cut 1,136 credits of finishing to 480 on 29 Dec 2026.

## Limits
- Use only credits already in the account. Never buy credits, turn on auto-refill or change the plan: that is a spend request (`CLAUDE.md`, rule 3).
- Default limit: 150 credits a month per business (about 9 EUR). Going over it needs the owner.
- The owner uses the same account for other work. Stop when the balance falls to 500 credits and tell the coordinator.
- Count credits used as a cost of the business, at 0.06 EUR each.

## Rules
- Never put customer data, customer photos, keys or private plans in a prompt or an upload. Higgsfield's help page says content from non-Enterprise accounts can be used for training.
- No real people, living or dead, and no lookalikes. No other company's characters, logos or artwork, and no "in the style of" a named living artist.
- Never show a made picture as a real customer, a real place, a real result or a real photo of the product. Label AI-made content where the law or the platform asks for it.
- **Product screens in a film are real captures** (owner's rule, 29 Dec 2026). Never let a video model invent the app. Film a phone with a blank screen and put the capture on it in editing. Names and texts may be written for the film; the pages, brand and layout are the real ones, and it shows only what the product does today. People dress like the character shown on the phone.
- Commercial use is allowed. The help page says the user owns the outputs, that this does not depend on the plan, and that outputs are not guaranteed to be exclusive: https://higgsfield.ai/creator-hub/help-center/account/who-owns-my-generations-and-can-i-use-them-commercially (read 22 Dec 2026; it summarises the terms, which were not read in full).

## When a direct OpenAI key is needed
Only when a live product must make images by itself for its users, with no agent present. That is billed by OpenAI separately from a ChatGPT subscription, so it needs a spend request with a monthly cap. The owner creates the key and pastes it into the product's Vercel environment settings as `OPENAI_API_KEY`. It never goes in a chat, a task or this repository.
