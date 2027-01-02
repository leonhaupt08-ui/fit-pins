# YouTube Shorts – daily runs (since 02.01.2027, owner request)

Channel: FitEssentials (@fitessentialsplans, UCi0Kcy91aWNxvigE6vQPMDw), via Zapier app YouTubeV4CLIAPI.
Language: ENGLISH only. Every video promotes the English 12-Week Gym Plan (https://payhip.com/b/njJ94)
until other English products exist. 2 runs per day (17:53 and 23:53 Berlin), 1 video per run, never more.

## Format (owner decision 02.01.): ALWAYS the 3D cartoon style ("Coach Brick" world)
Engine: `videos/coach-src/` (three.js, `scene2.html`). Episodes are JSON files `ep_cN.json`.
Variety is required ("ab und zu andere Eindrücke, Menschen, Aktivitäten"): rotate
- sets: `gym`, `home` (living room, sofa), `park` (trees, path, bench)
- cast presets: coach (host in most episodes), newbie, gymgirl, bro, mom, grandpa, runner
  (any preset can be overridden: shirt, hair short/long/ponytail/bun/curly/bald, cap, beard, skin …)
- activities (`act`): squat, squat_bad, run, jacks, curl, curl_bad, press, sit, scroll, celebrate, tired
- poses: idle wave point shrug facepalm thumbs self talk1 talk2 hips celebrate think flex cross nervous phone
- formats: reading excuses (cards), rating mistakes (stamps ❌/✅), beginner questions, myths vs facts,
  "types of people at the gym", home-workout with mom/grandpa, park run, 12-weeks-later transformation.
Never repeat the same set + format twice in a row. Keep it funny, short (25–35 s), hook in the first line.
Last line is always the CTA: "... My 12-week gym plan ... Link on my channel!" (end card shows the cover).

## Each run
0. Owner request (02.01.): on 02.01.2027 (Berlin) make NO new episode – only upload a file still listed in
   `videos/ready.json`, otherwise stop. From 03.01. normal: 2 new episodes per day.
1. `git pull`. Read `videos/yt_log.json`. If a video was already uploaded by claude in the last 4 hours, stop.
   If `videos/ready.json` lists a rendered, not yet uploaded file, upload that one (step 5) instead of making a new one.
2. Write ONE new episode `videos/coach-src/ep_cN.json` (next free N; copy the structure of ep_c2.json).
   Line fields: who, text, shot (wide/med/close/low), focus, pre, gap, poses[{p,at,who}], acts[{who,act,extra}],
   card{user,ini,col,lb,text}, stamp{text,ok,at}, phone, brow. Cast fields: preset, x (-1.2..1.2 on screen in
   wide, |x|>1.5 only shown with focus), z, voice, act (permanent). Each speaker needs a distinct voice:
   coach SOYHLrjzK2X1ezoPC6cr; female cgSgspJ2msm6clMCkdW9, FGY2WhTYpPnrIDTdsKH5, EXAVITQu4vr4xnSDxMaL;
   male TX3LPaxmHKxFdv7VOQHJ, iP95p4xoKVk53GoZ742B, bIHbv24MWmeRgasZH58o, IKne3meq5aSn9XLyUdCD; narrator SAz9YHcvj6GT2YYXdXww.
3. Setup once per container: `cd videos/coach-src && npm i three@0.170.0 && (python3 -m http.server 8765 &)`.
   `python3 mkvo.py ep_cN.json` prints the dialogue → `vidiq_voiceover_generate` (only if balance >= 8;
   owner approved ~5 credits/video). Poll, download mp3 as cN_vo.mp3, save turns as cN_res.json, then
   `python3 build2.py ep_cN.json cN_vo.mp3 cN_res.json && node rend2.js cN` (check 4–6 frames with
   `node rend2.js cN 30,200,...` first) and ffmpeg
   (`-framerate 30 -i fr_cN/%05d.jpg -i cN.wav -c:v libx264 -pix_fmt yuv420p -profile:v high -crf 20 -c:a aac -b:a 160k -shortest -movflags +faststart`).
   If credits < 8: make no video, tell the owner credits are low (3D episodes need voices).
4. Save as `videos/Coach-N-<slug>.mp4`, commit ep json + res json + mp4 (never fr_*, wav, mp3), push, wait ~90 s.
5. Upload with Zapier `youtube_upload_video` (exactly ONE Zapier call per video – Free plan, 100 tasks/month,
   owner decision 02.01.): video = https://leonhaupt08-ui.github.io/fit-pins/videos/<file>,
   privacy_status "public" (directly, no second PUT call), made_for_kids false, default_language/default_audio_language "en",
   category_id "17", notify_subscribers true, tags, title (< 70 chars, ends "#shorts"), description (hook line, a comment prompt like
   "Drop your worst … in the comments 👇", "👉 12-Week Gym Plan for Beginners: link on my channel", 5–7 hashtags,
   and the line "Animated cartoon – AI voices"). No synthetic-media PUT (obviously animated cartoon, not realistic).
   If the upload is throttled/fails: do not retry in this run; leave it in ready.json for the next run and tell the owner.
6. (removed – no extra status call)
7. Append to yt_log.json (story cN, format, set), remove the file from ready.json, commit + push.
   Report briefly in German: title, link, credits left.

## Never
Delete or edit existing videos, comments or channel settings; upload German videos; upload more than
1 video per run; spend credits on anything but these voiceovers; go back to the old chat-story format.
