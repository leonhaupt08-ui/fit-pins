# Daily Pin Playbook – Fit Essentials (Pinterest: Lildesports)

The daily scheduled session follows this file. Goal: publish **5 new pins per day**, spread over five runs
(about 9:00, 12:00, 15:00, 18:00 and 21:00 Europe/Berlin) that follow the
pattern of the account's best performers, without the owner having to do anything.

## Daily run

1. Work in this repository (`leonhaupt08-ui/fit-pins`, branch `main`).
2. Open `queue.json`. Count the pins with `posted_at` = today (Europe/Berlin date). This run posts
   **up to 1 pin**, and never more than **5 pins per day** in total.
   Take the oldest entries with `"status": "queued"` whose image `pins/<slug>.jpg` exists in the repo
   **and was pushed in an earlier run** (GitHub Pages needs a minute or two to publish new files –
   never post an image pushed in the same run).
3. Post each one with the Zapier tool `pinterest_create_pin` (selected_api `PinterestCLIAPI`,
   action `create_pin`):
   - `board_id`: entry `board_id`
   - `image_url`: `https://leonhaupt08-ui.github.io/fit-pins/pins/<slug>.jpg`
   - `source_url`: entry `product_url`
   - `title`, `description`: from the entry
4. On success set `"status": "posted"`, `"posted_at": "<YYYY-MM-DD>"`, `"pin_id": "<id>"`.
   On failure set `"status": "failed"` and `"error": "<short reason>"` and do not retry more than once.
5. The queue already contains redesigned pins for the owner's existing products (added on the owner's request,
   entries 016+). Post them in order. **New entries only from new products.** Do not create entries from products that already appear in the account's
   old pins (the owner wants new products). New entries are created only from products the owner sends
   in the chat (Amazon partner link + photo/screenshot); those are added to `queue.json` right away.
   If the queue is empty, post nothing and tell the owner in German that new product links are needed.
   Collage pins (`"layout": "collage"`, 4 product images) link to a guide on the website instead of Amazon;
   post them like any other entry. On the owner's request (26.11.) Claude may also create new collage,
   gift-guide or seasonal pins from products already in `data/catalog.json` when the queue runs low.
   New products always go to the front of the queue and are also added to `data/catalog.json` +
   `assets/products/<ASIN>.jpg` with `"new": true`, then `python3 site-build/build.py` is run.
6. Commit and push (`git -c push.negotiate=true push origin main`). Commit message: `Daily pins <date>`.
7. Finish with a short summary in German: which pins were posted (with links
   `https://www.pinterest.com/pin/<pin_id>/`), how many are still queued.

**Stop conditions:** if Zapier says the Pinterest connection needs a paid plan, is stale or needs
reconnecting, do **not** keep trying. Post nothing, send a push notification in German saying that the
Zapier trial/connection has ended and the owner should tell Claude, and end the run.

## Since 09.12.2026 (owner request): 3 automatic pins per day + 2 manual pins

Analytics showed that almost all reach comes from the owner's own pins made in the Pinterest app
(plain photos, no text), while the designed text pins get very little. So:
- Runs are at 9 / 15 / 21 Berlin time, **max 3 automatic pins per day**.
- Non-collage queue entries have `"style": "plain"` (photo only, no text). Their images are made with
  `python3 tools/render_plain.py` (renders all queued plain entries that have no image yet).
  New product entries also get `"style": "plain"`. Christmas collages keep their design.
- **9:00 run only:** additionally take the next 2 queued non-collage entries, set `"status": "manual"`,
  `"manual_at": "<date>"`, and include them in the German report for the owner to post by hand in the
  Pinterest app: image link `https://leonhaupt08-ui.github.io/fit-pins/pins/<slug>.jpg` (to save),
  title, description, link (`product_url`) and board name. Board names: 1110207814332820701 Men's Outfits,
  1110207814332818580 Leggings, 1110207814332818565 Women's Outfits, 1110207814332820674 Women's Shorts,
  1110207814332850044 Women's Tops, 1110207814332971379 Men's Shoes, 1110207814332963572 Women's Shoes,
  1110207814332816389 Equipment, 1110207814333075869 Abnehmen Rezepte, 1110207814333075870
  Trainingsplan für Anfänger, 1110207814333075937 Home Workout ohne Geräte (the last three created 26.12 on
  owner request for the own products; Home-Workout product: payhip.com/b/9DUPk).
  1110207814333084437 Gym Workout Plan for Beginners (English board, created 31.12; English Gym-Plan product:
  payhip.com/b/njJ94, entries with `"lang": "en"`).

## Since 05.01.2027 (owner decision 02.01.): Zapier Free plan – 1 pin per day
Zapier trial ended 01.01.; Free plan = 100 tasks/month, and from 05.01. every Zapier call costs 1 task.
Budget: 2 YouTube uploads/day (~62) + 1 pin/day (~31). So from 05.01.: post **max 1 pin per day, only in
the 9:00 run**; the 15:00 and 21:00 runs post nothing. English entries first (if not_before reached).
No verification GET after posting (save the returned id). Never retry more than once.

## Since 26.12.2026 (owner request): own product – 12-Wochen Gym-Plan (Payhip)

The owner sells own digital products on Payhip (no affiliate label needed).
- Queue entries with `"layout": "own-product"` promote it. Their images are already made
  (`pins/190-…` to `pins/195-…`); do **not** re-render them with render_plain.py.
- Since 26.12 there are two own products: Gym-Plan https://payhip.com/b/EeGZQ and
  Abnehm-Essensplan https://payhip.com/b/o3gbG. Pins `190-…` to `215-…` promote them (images already made).
- `"not_before": "YYYY-MM-DD"`: skip the entry (for posting **and** for the 9:00 manual handoff) until
  that Berlin date. This spaces own-product pins to max 1 per product per day (so max 2 own-product
  pins per day, still max 3 automatic pins per day in total). The 14-day rule applies only to Amazon
  products, not to these (each pin has a different design and hook).
- Pick order: among entries whose `not_before` has been reached, post the one with the earliest
  `not_before` first, but never a second pin for the same `product_url` on the same day.
- Own-product pins need no "Werbung | Affiliate-Link" line.
- Owner decision 26.12: Claude posts **all** own-product pins automatically. Never mark `own-product`
  entries as "manual" (the 9:00 manual handoff only applies to Amazon product entries; if there are none,
  skip the handoff and say so briefly). Claude decides what and when to post within these rules and tells
  the owner in the report when something should change (e.g. a pin type performs badly).
- When all own-product pins are posted and nothing else is queued, say so in the German report.

## Creating new entries

Only for **new** products the owner sends (link + image). The steps below that read old pins are kept
only as reference for the entry format – do not use old products for new entries.

Reference (old method):

1. Read the account's pins via Zapier `pinterest_make_api_get_request`
   (`https://api.pinterest.com/v5/pins`, `page_size` 100, follow `bookmark`). Large results are saved to
   a file – parse that file with Python instead of reading it into context.
2. Optionally read `https://api.pinterest.com/v5/user_account/analytics/top_pins`
   (`sort_by` IMPRESSION or SAVE, last 90 days) to prefer what performs.
3. Only use pins whose link is `amazon.de` and whose ASIN (the 10 characters after `/dp/`) is **not**
   already in `queue.json`. Skip pins whose image is not portrait (height < width).
4. Priority: **outfits / clothing** (leggings, sweatpants, gym sets, shorts, tops, hoodies) first –
   these bring ~90 % of the account's reach. Equipment and gadgets only occasionally (max 2 of 10). Mix men's and women's products every day.
5. Each entry:
   - `slug`: next running number + short kebab-case name, e.g. `12-black-seamless-leggings`
   - `product_url`: `https://www.amazon.de/dp/<ASIN>?tag=lilmedia-21`
   - `source_image`: the pin's `media.images["1200x"].url`
   - `board_id`: see table below
   - `tag`: `OUTFIT IDEA` for clothing, `GYM ESSENTIALS` for equipment, `RECOVERY` for recovery
   - `headline`: 2–3 short lines in CAPS, separated by `<br>`, max ~12 characters per line,
     search-style words (e.g. `BLACK<br>LEGGINGS<br>GYM OUTFIT`). Never repeat a headline already used.
   - `subline`: one short English line (e.g. `High waist · seamless · easy to style`)
   - `position`: CSS background-position that keeps the product visible (default `center 35%`)
   - `title`: English, keyword first, max 100 characters, no hype (e.g.
     `Black Leggings Gym Outfit | High Waist Seamless Leggings`)
   - `description`: 2 English sentences with search keywords and styling idea, then a blank line,
     `Werbung | Affiliate-Link`, blank line, 4–5 hashtags
   - `status`: `queued`

## Designs

Pins must not all look the same. Before rendering new entries run `python3 tools/assign_styles.py`
(gives each queued entry a rotating `style`: dark, darkphoto, cream, color, card, minimal), then
`node tools/render.js`.

## Rules (must follow)

- Every description contains `Werbung | Affiliate-Link` (German law).
- No health or weight-loss promises ("lose weight", "burn fat", "cures", "boosts testosterone" …).
- No other brands' logos in the overlay text; product photos stay as they are.
- Max 5 pins per day, never the same product twice within 14 days. If no queued pin was pushed in an
  earlier run (e.g. queue was empty), render new ones, push, and post them in the next run.
- Never edit or delete existing pins, boards or the profile.
  (Exception done once on the owner's request on 26.11.2026: the 64 old same-looking pins were deleted;
  they have `"status": "deleted"` in queue.json and their `-v2` redesigns are queued. Ignore deleted entries.)

## Boards

| Board | id |
|---|---|
| Men's Gym Outfits & Athleisure | 1110207814332820701 |
| Gym Leggings Outfits for Women | 1110207814332818580 |
| Women's Gym Outfits \| Workout Fits | 1110207814332818565 |
| Women's Gym Shorts \| Workout Shorts | 1110207814332820674 |
| Women's Gym Tops & Sports Bras | 1110207814332850044 |
| Men's Gym & Running Shoes | 1110207814332971379 |
| Women's Gym & Running Shoes | 1110207814332963572 |
| Gym Equipment, Recovery & Home Gym (equipment AND recovery products) | 1110207814332816389 |
| ~~Muscle Recovery & Sleep Essentials~~ (do not use, empty, may be deleted) | 1110207814332963633 |

- Never call `/v5/ad_accounts` (or other ads endpoints) through Zapier: on 11.12.2026 it returned an
  auth error and made the Pinterest connection stale (same as pin PATCH). Only use the analytics, pins
  and boards GET endpoints listed above.

## Since 11.12.2026 (owner request): German pins
The affiliate links go to amazon.de, so the buyers must be German speakers. All new product pins get a
German `title` and `description` (keep "Werbung | Affiliate-Link", German hashtags, `"lang": "de"`).
Post title/description exactly as in queue.json. The Christmas collages (169–180) keep English text
because the text is in the image and the guides on the website are English.
