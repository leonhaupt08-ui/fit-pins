# YouTube Shorts – daily runs (since 02.01.2027, owner request)

Channel: FitEssentials (@fitessentialsplans, UCi0Kcy91aWNxvigE6vQPMDw), via Zapier app YouTubeV4CLIAPI.
Language: ENGLISH only. Every video promotes the English 12-Week Gym Plan (https://payhip.com/b/njJ94)
until other English products exist. 2 runs per day (17:53 and 23:53 Berlin), 1 video per run, never more.

## Each run
1. `git pull`. Read `videos/yt_log.json`. If a video was already uploaded by claude in the last 4 hours, stop.
2. Write ONE new chat story (English, POV hook, fictional, beginner-gym theme) and add it to
   `videos/story-src/stories.json` as `enN` (next free number). Copy the fields of `en4` (col, cover, plan, ph, fic, cta).
   Structure: hook, ~6 messages with the problem, friend sends the plan (`["img","engym-05c.png"]`),
   `["card","12 weeks later…"]`, ~4 messages payoff. Keep it believable and modest (no medical claims,
   no "lose 20 kg" promises). Do not repeat a hook from yt_log.json. Lowercase chat style, a few emojis.
3. Voices (vidIQ, ask nothing – owner approved ~5 credits/video while credits last):
   check `vidiq_balance`; if >= 8 credits: `python3 mkdlg.py enN` gives the turns; call
   `vidiq_voiceover_generate` with `dialogue` (Narrator SAz9YHcvj6GT2YYXdXww; pick Me/Friend from:
   female cgSgspJ2msm6clMCkdW9, FGY2WhTYpPnrIDTdsKH5, EXAVITQu4vr4xnSDxMaL; male TX3LPaxmHKxFdv7VOQHJ,
   iP95p4xoKVk53GoZ742B, bIHbv24MWmeRgasZH58o, IKne3meq5aSn9XLyUdCD). Poll, download the mp3
   (assets.vidiq.com), save the `turns` result as `enN_res.json`, then in videos/story-src:
   `python3 sync.py enN enN_vo.mp3 enN_res.json && node render.js enNv && python3 sndv.py enN`
   and ffmpeg (`-framerate 30 -i fr_enNv/%05d.jpg -i enNv.wav -c:v libx264 -pix_fmt yuv420p -crf 20 -c:a aac -shortest -movflags +faststart`).
   If credits < 8: no voice; `node render.js enN`, encode with a silent audio track; tell the owner credits are low.
   No message pop sounds (owner request).
4. Save as `videos/Story-EN-N-<slug>.mp4`, delete the frame folders/wav/npy (do not commit them), commit + push, wait ~90 s.
5. Upload with Zapier `youtube_upload_video`: video = https://leonhaupt08-ui.github.io/fit-pins/videos/<file>,
   privacy_status "private", made_for_kids false, default_language/default_audio_language "en", category_id "17",
   tags, title (< 70 chars, ends "#shorts"), description (hook line, "Fictional story – the plan is real 😉",
   "👉 12-Week Gym Plan for Beginners: link on my channel", 5–7 hashtags).
6. Then `_zap_raw_request` PUT https://www.googleapis.com/youtube/v3/videos?part=status with body
   {"id":"<id>","status":{"privacyStatus":"public","selfDeclaredMadeForKids":false,"embeddable":true,
   "publicStatsViewable":true,"license":"youtube","containsSyntheticMedia":true}}.
7. Append to yt_log.json, commit + push. Report briefly in German: title, link, credits left.

## Never
Delete or edit existing videos, comments or channel settings; upload German videos; upload more than
1 video per run; spend credits on anything but these voiceovers.
