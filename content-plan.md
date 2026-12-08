# Content plan — nomadechosounds.com

Each scheduled run publishes the FIRST unchecked topic, then ticks it here with the date and URL.
Use only the facts below (they come from the owner's own measurements). Never invent numbers.
If a topic says BLOCKED, skip it. If no unblocked topic is left, publish nothing and ask the owner for new material.

## Locations confirmed by the owner
- Mountain streams and rivers: Tian Shan mountains near Almaty.
- Lake waves and shore sounds: Kapchagay reservoir shore.
- Soft Marsh Water (video JYSK0zeIStk): a small stream in marshland near the Kapchagay reservoir.
- Rain with video (under a roof): Tian Shan foothills. Black-screen rain: recorded at an open window at home in the city (Almaty), Zoom H5 on the windowsill, around 4 AM.
- Rain measurement (owner, ffmpeg, 2026-11-19), raw take, no thunder, no processing: 15:00 section (19:20–34:20 of a 37:53 take), 48 kHz / 24-bit stereo. Integrated -31.5 LUFS; LRA 2.6 LU (10–95th pct -32.5…-29.8 LUFS); RMS -35.1 dBFS; RMS per 10 s window median -35.8, 10–90 % -36.4…-33.6 dBFS (spread 2.8 dB); sample peak 0.0 dBFS in 6 of 90 ten-second windows (single heavy drops hitting the window ledge, 63–250 Hz), median peak per 10 s -12.9 dBFS; stereo correlation +0.32. Octave bands (dBFS): 31.5 Hz -52.2, 63 -49.0, 125 -46.4, 250 -46.7, 500 -43.2, 1k -43.0, 2k -43.8, 4k -47.0, 8k -49.7, 16k -56.2. Peak 500 Hz–2 kHz; +1.5 dB/oct 63 Hz→1 kHz; -3 dB/oct 2→8 kHz; -6.5 dB 8→16 kHz. Not white or pink. Different method from the 400 ms water measurements: do not compare directly. Published on /rain-sounds-for-sleeping/ and /nature-sound-measurements/ on 2026-11-19.
- Rain, same take, 400 ms method (owner, 2026-11-19; source video qawIRhqPFTM, raw file ZOOM0025): 2250 windows, no overlap, both channels pooled. RMS median -35.91 dBFS; std 1.51 dB; P5/P95 -36.89/-33.56 (P95–P5 3.33 dB); min/max -37.55/-21.19; RMS >median+6 dB 36 windows (1.6 %), >+10 dB 14 (0.6 %); window peak median -20.93, max 0.00 dBFS; peak >median peak +6 dB 154 (6.8 %), +10 dB 61 (2.7 %). Loud windows = single heavy drops on the ledge. Pearson L/R +0.504. DROP the ffmpeg aphasemeter +0.32 (different method, owner decision 2026-11-19). Peak-based ticks (window peak > median peak +10 dB): 2.7 %.
- Mountain Brook rerun (owner, measure_400ms.py, 2026-11-19), source ZOOM0005, 20.04.2026, 20:31 long. 5:00–19:55 (2237 windows): median -28.90 dBFS, std 0.31, P95–P5 1.04, RMS >+6/+10: 0/0, window peak median -14.55, peak >+6 dB 12 (0.5 %), >+10 dB 0, Pearson +0.587, balance L +3.63 dB, <40 Hz 0.055 %, centroid 1102 Hz (whole part, owner script). 0:20–19:55 (part used, 2937 windows): std 0.32, P95–P5 1.06, peak >+6 dB 15 (0.5 %), max sample peak -4.69 dBFS, Pearson +0.586, balance +3.62. The site 0.58 IS Pearson. For topic 10 use Pearson for both: brook +0.59, rain +0.50. Site numbers 0.31/1.04 match the 5:00–19:55 run, NOT an "85 s excerpt of an 18 min take" — corrected on all pages 2026-11-19 (owner said yes). Tone centre and drift: old method undocumented; recompute with tools/measure_400ms.py (definitions added 2026-11-19). Video master: +11.5 dB gain, limiter, one 42 s stretch removed, looped, about -18.9 LUFS. In the main data table since 2026-11-19.

- Noise tracks (white, pink, brown, grey, blue): never generated. Made from the owner's own recordings (streams; water from an old steel pipe left from Soviet-era construction (owner mentions a dam) on a Tian Shan riverbank, now sunk into the slope and overgrown with moss, feeding its own tiny stream) by equalising, filtering and taming peaks in an editor. Owner's firm principle: no generated noise.

## Rule for every new article
- Insert the Ko-fi note block (`<aside class="support">…A note from Andrey…</aside>`, copy it exactly from /tinnitus-masking-sounds/, including the photo) inside the article, right after the main "Listen" videos and before the medical note. Not only in the footer.

- SEO head for every new article (copy the <head> of /recordings/mountain-river/ and change only the page-specific values):
  - `<title>` at most 60 characters, key phrase first, no " · Nomad Echo Sounds" suffix if it pushes past 60.
  - `<meta name="description">` at most 160 characters.
  - Keep the favicon / apple-touch-icon / manifest / theme-color lines exactly as they are.
  - `og:image` = one of the 16:9 files in /assets/share/ (pick the photo that fits the topic), with og:image:width 900 / height 506.
  - JSON-LD as an `@graph`: the Article with `image` (the 16x9, 4x3 and 1x1 versions of the same photo), `author` = the Person node for Andrey (with sameAs YouTube), `publisher` = {"@id":"https://nomadechosounds.com/#org"}, plus the Organization node. Copy both nodes from /recordings/mountain-river/.
  - Add the new URL to sitemap.xml with today's date as lastmod, and update the lastmod of any existing page you change.

- Pinterest: feed.xml and the pin image in /assets/pins/ are built automatically on deploy from sitemap.xml. Optionally add a line to PINS in scripts/build_feed.py with a different photo and a short key-number subtitle for the new article.
- Answer first: the first paragraph of every article starts with "<b>Short answer:</b>" and answers the page's question in 2–3 plain sentences with the key number(s). AI search engines and Google quote this paragraph, so it must make sense on its own.
- FAQ block: every new article ends with `<h2 id="faq">FAQ</h2>` placed right before the medical note (`<div class="note">`), with 4 questions as `<h3>` and answers as `<p>` of 2–4 plain sentences. Questions are phrased the way people type them into Google (e.g. "Are river sounds good for sleep?"). Answers use ONLY facts and numbers already written in the same article: no new claims, no medical advice beyond the article's sources. Add a matching FAQPage node to the page's JSON-LD `@graph` (`"@id": "<page URL>#faq"`) whose question and answer texts are word-for-word identical to the visible ones. Copy the format from /river-sounds-for-sleep/.
- Video markup is automatic: scripts/add_video_schema.py adds VideoObject data on deploy for every embedded channel video listed in data/videos.json. Do not write VideoObject by hand.
- Measurement data page: whenever an article reports measurements of a recording that is not yet in /nature-sound-measurements/, add a column to its table and a row to measurements.csv (same units, "—" or empty if not measured), update "Updated <date>" and dateModified there, and its sitemap lastmod.
- Titles for "best" and comparison articles end with the current year in brackets, e.g. "(2026)". Do not add a year to other titles.

## Queue

- [x] 1. Mountain Brook — recording page with full measurements. Slug: /recordings/mountain-brook/
  - YouTube video: i1Un95nTRa0 ("Tinnitus Relief Sound Masking · Mountain Brook"). Location: Tian Shan mountains near Almaty (owner confirmed: all streams and rivers are recorded in the Tian Shan).
  - Source: mountain brook, 20.04.2026 (ZOOM0005), 20:31 take; analysed section 5:00–19:55 (15 min). Corrected 2026-11-19 with owner approval (was "18 min take, 85 s excerpt").
  - Loudness variation (std of level, 400 ms windows) 0.31 dB; P95–P5 spread 1.04 dB; zero frames >6 dB above median (no transients).
  - Drift across the excerpt 0.2 dB RMS; spectral centroid 1115–1136 Hz; no tonal peaks; sub-40 Hz energy 0.059%; no clipping; loop seam 0.00 dB.
  - Flaw found: left channel 3.5 dB louder than right (L/R correlation 0.58); fixed with a pan filter before looping.
  - Chain: trim spoken slate (keep 0:20–19:55), channel balance, high shelf −5 dB at 6 kHz, no compressor, peak-normalise to −3 dBFS, loop.
  - Lesson: the spot looked like a splashy cascade in photos and was almost rejected; rocks atomise the flow into even foam. Never judge by a photo; measure.
- [x] 2. Mountain River — recording page with full measurements. Slug: /recordings/mountain-river/
  - YouTube video: GM9wlcADK_s (now titled "Sleep Sounds for Insomnia · Mountain River"). Location: Tian Shan mountains near Almaty (owner confirmed: all streams and rivers are recorded in the Tian Shan).
  - Source: noisy-but-constant mountain river, 2026; 26.3 min take; spoken slate at start.
  - Core section (4–24 min): loudness variation 0.62 dB; P95–P5 2.04 dB; transients >6 dB 0.031%, >10 dB 0.000%; no tonal peaks.
  - Drift over 20 min 0.6 dB RMS; centroid 1142–1182 Hz; sub-40 Hz 0.04%; peak −6.2 dBFS, RMS −30.3 dBFS (recorded at a good level); L/R balance −0.46 dB.
  - Chain: keep 0:30–26:00, small channel-balance correction, high shelf −5 dB at 6 kHz, +2.1 dB normalisation, loop (about 18 repeats in a full night track).
- [x] 3. How to use a masking sound at night — practical guide with an FAQ block (FAQPage structured data that matches the visible text). Slug: /how-to-use-masking-sounds-at-night/
  - Speaker vs headphones, volume (comfortable, below the tinnitus or at the blend point as audiologist sources describe), timers, consistency.
  - MUST fetch and cite 2–3 authoritative sources (audiology/clinic/national health pages). No medical advice beyond what they say.
- [x] 4. How we record water sounds: our field setup. Slug: /how-we-record-water-sounds/ — PUBLISH ON FRIDAY 30 OCTOBER 2026.
  - Title (max 60 chars), e.g. "How We Record Water Sounds: Our Field Setup". Short answer first: Zoom H5, fur windscreen, a little back from the water (or in it, at Kapchagay), long takes on quiet weekdays.
  - Share image: /assets/share/kapchagay-zoom-h5-in-water-16x9.jpg (4x3 and 1x1 versions exist too). Add a PINS line in scripts/build_feed.py: ("kapchagay-zoom-h5-in-water", "Zoom H5 standing in the water") and a PIN_EXTRA line ("b", "gorge-stream-setup-mossy-boulders", "A recorder, a stone, a mountain stream").
  - Facts you may use (owner-confirmed, do not add others, do not invent recorder settings, gain values, mic modes or EQ numbers):
    - Audio: Zoom H5, WAV 48 kHz / 24-bit, always with a fur windscreen. Video separately on an iPhone 16 Pro in 4K. A full-size tripod with a phone holder, and a small flexible tripod.
    - Placement: recorder on a stone or on the grass a short distance back from the water, so splashes blend into one layer. At the Kapchagay reservoir (near Konaev, Almaty Region, spring 2026) the recorder stood on the flexible tripod right in the shallow water to record small waves.
    - Takes of about 20 minutes or more; a spoken slate at the start; the recordist walks away during a take so footsteps don't reach the recorder.
    - Backstage Shorts from @NEFieldRecording (owner-confirmed, his own footage) to embed as <div class="short"> with youtube-nocookie: ltGrxAJ6UxI = Kapchagay reservoir shore, spring 2026 (put it in the Kapchagay/in-the-water part); FOLE7sBIHL8 = recording rain in the mountains; N2j2vbMwyS0 = Maiden's Tears (Devichi Slyozy) waterfall, Alma-Arasan gorge. Do NOT state the waterfall's altitude (unconfirmed).
    - Recording level example: Mountain River peaked at -6.2 dBFS with RMS -30.3 dBFS, so the final track needed only +2.1 dB gain (link /recordings/mountain-river/).
    - Spots: weekdays, far enough from roads that engine noise disappears; even, foamy water rather than single splashes; every take is measured (link /nature-sound-measurements/).
    - Places: Big Almaty gorge at 1,466 m (autumn 2026), the Alma-Arasan gorge, the mossy pipe spring (macro setup), Kapchagay shore.
  - Photos to use (all in /assets/img, each has a .webp; width 1000 height 1500; use the .photo-pair layout from /tian-shan-field-recordings/ for pairs): kapchagay-zoom-h5-in-water, gorge-stream-setup-mossy-boulders, gorge-cliff-setup, mossy-spring-flex-tripod, mossy-pipe-setup, kapchagay-gravel-shore-setup, mossy-spring-macro-screen. Write honest alt text describing what is visible.
  - Link to /tian-shan-field-recordings/ for the full field notes. Add the Ko-fi note block as for every article.
- [x] 5. Best natural sounds for tinnitus (2026): ranked by our own measurements. Slug: /best-natural-sounds-for-tinnitus/
  - Rank only recordings that are on /nature-sound-measurements/ (brook first, river second, birdsong last with why). Link the data page. Short answer first.
  - Cite the same research as /tinnitus-masking-sounds/ (Henry et al. 2004; Wan Mohamad et al. 2018). No medical claims beyond them.
- [x] 6. Brook vs river vs birdsong for sleep: a measured comparison (2026). Slug: /brook-vs-river-vs-birdsong-sleep/
  - One comparison table from the data page, then which to choose when (headphones vs speaker, light vs heavy sleeper — keep this as practical listening advice, not medical advice).
<!-- 2026-11-09 owner decision: topics 7–9 are now search-demand topics (what people actually type into Google).
     The technical topics (compressor, stereo balance) moved down to 10–11; use them as sections inside articles where they fit. -->
- [x] 7. River sounds for sleep: real mountain river recordings. Slug: /river-sounds-for-sleep/ — PUBLISH TUESDAY 10 NOVEMBER 2026.
  - Search intent: "river sounds for sleep", "river sounds for sleeping 8 hours", "mountain river sounds". Title (max 60 chars), e.g. "River Sounds for Sleep: Real Mountain River Recordings". No year in the title.
  - Short answer first: a steady mountain river recorded in the Tian Shan near Almaty; our measured Mountain River varies only 0.62 dB in loudness and has almost no sudden peaks, which is why it works through the night. Link /recordings/mountain-river/ and /nature-sound-measurements/.
  - Main "Listen" block: embed GM9wlcADK_s (Mountain River, the measured one) first. Then a short list of the owner's other river videos, taken ONLY from data/videos.json with their real IDs and titles (e.g. Gb03IkixcuA, N6E7g5kyC5Y, YP6E9KC6XvA, z0w31zFknDQ, RsbZOXU2-88). Describe each only by what its title says.
  - Sections: why a river rather than a brook (more low-frequency body, use the centroid numbers from the data page), speaker vs headphones (link /how-to-use-masking-sounds-at-night/), "how loud" in general terms only.
  - Use the Mountain River facts from topic 2 above only. Never invent numbers. Ko-fi block as usual.
- [x] 8. Natural white noise from real water (not generated). Slug: /natural-white-noise-real-water/
  - Search intent: "natural white noise", "real white noise", "white noise vs nature sounds". Title e.g. "Natural White Noise Made from Real Water, Not Generated".
  - Short answer first: every noise track on the channel (white, pink, brown, grey, green, blue) is made from the owner's own water recordings, never from a noise generator.
  - Facts: noise tracks are made only from the owner's recordings of streams and of water running through an abandoned steel pipe left from dam construction on a Tian Shan riverbank; shaped by equalising, filtering and taming peaks in an editor. Embed the pipe short V0CaA8UVzHE (vertical, use the .short wrapper). Do not invent EQ settings or frequencies; describe the method in general terms only.
  - Listen block: noise videos from data/videos.json with real IDs (e.g. mBQ0TYeE-Ss white, ZguXT97jyl4 pink, t2lgwhHXszg brown, gfsGmFkmhUs grey, IhzxO9kS4vE green, gR9QGIEyCac blue). One line each, only from the title.
  - A short section "why we never use a compressor": it lifts background noise and recorder hiss and flattens natural dynamics; we use only trim, balance, a gentle high shelf and normalisation (Mountain River example: peak -6.2 dBFS, RMS -30.3 dBFS, only +2.1 dB gain needed).
- [x] 9. Rain sounds for sleeping: real rain, no thunder or with thunder. Slug: /rain-sounds-for-sleeping/
  - Search intent: "rain sounds for sleeping", "rain sounds black screen", "rain on window sounds". Title e.g. "Rain Sounds for Sleeping: Real Rain, Black Screen, No Ads".
  - Short answer first: real rain recorded by the owner — black-screen rain from a window at home in Almaty, rain with video under a roof in the Tian Shan foothills (see "Locations confirmed by the owner"). No rain measurements exist yet: do NOT state any numbers about rain.
  - Listen block grouped by what people look for, using only videos from data/videos.json with real IDs and their titles: steady rain no thunder (KJGQpNkAD4Q, 6uarWPUkNXg), rain with thunder (j4kJ0v3xFjg, IiV3rWl4H3U), short sessions (1ucsbJmA0e0, n8XxHcXzXY4), rain mixed with water (nXfx4Isi1BY, vKP4_jDg8aM).
  - Practical advice: thunder vs no thunder for light sleepers, timer vs all night (general, link /how-to-use-masking-sounds-at-night/). Embed FOLE7sBIHL8 (recording rain in the mountains short, .short wrapper).
- [x] 10. Stereo balance and why 3.5 dB matters in headphones over a night. Slug: /stereo-balance-sleep-sounds/
  - Use the Mountain Brook imbalance (L +3.5 dB, correlation 0.58) and the fix. Keep claims about perception general and sourced.
- [x] 11. (merged into topic 8, 2026-11-13: section "Why we never use a compressor") Why we never use a compressor on nature recordings. Slug: /no-compressor-nature-recordings/ — SKIP if topic 8 already covers it well; then tick it as "merged into topic 8".
  - A compressor lifts the background noise and recorder hiss of natural recordings and flattens natural dynamics; we use only trim, balance, a gentle high shelf and normalisation. Use the Mountain River level figures as the example.
- [x] 12. Water vs brown noise: a measured comparison (2026). Slug: /water-vs-brown-noise/ — UNBLOCKED 2026-12-02. Focus on STEADINESS, PEAKS, TONE and LOW END (the spectrum/colour part is already published on /what-color-noise-is-water/: link to it, do not repeat its table). Owner's measurements, tools/measure_400ms.py, 2026-12-02:
  - Our brown noise track (owner's file M21_brown.wav, a finished master shaped from his own recordings, 28:35, 48 kHz stereo; which YouTube video it is was NOT confirmed — do not label any embedded video as "the measured track"): RMS per 400 ms window median -22.49 dBFS, std 0.48 dB, P5/P95 -23.22/-21.63 (P95–P5 1.59 dB), RMS > median+6 dB: 0 windows; window peak median -8.48, max -1.50 dBFS; window peaks > median peak +6 dB: 15 (0.3 %), +10 dB: 0; tone centre (spectral centroid, 10 s chunks) median 535 Hz, P5–P95 501–565 Hz; drift (minute levels) std 0.06 dB, max–min 0.22 dB; energy below 40 Hz 0.738 %; slope -5.69 dB/oct, 1.10 dB off a straight line; bands vs 1 kHz: 125 Hz +13.8, 250 +10.7, 500 +6.9, 2k -6.0, 4k -13.1, 8k -16.9; Pearson L/R +0.798; balance L +1.92 dB. (A second file B21_brown_1304Z1.wav is the same audio 6.6 dB quieter — identical numbers otherwise.)
  - Mountain Brook, same script, 5:00–19:55: std 0.31 dB, P95–P5 1.04 dB, RMS > +6 dB: 0; window peaks > +6 dB 12 (0.5 %), +10 dB 0; tone centre median 1104 Hz, P5–P95 1082–1123 Hz; drift std 0.03 dB, max–min 0.14 dB (14 full minutes); below 40 Hz 0.054 %; Pearson +0.587; balance L +3.63 dB. NOTE: the data table still shows tone centre 1115–1136 Hz, drift 0.2 and <40 Hz 0.059 % from the OLD undocumented method — when you quote the new-method numbers say "measured with the same script on 2 December 2026" so readers do not see a contradiction.
  - Mountain River, same script, WHOLE 26:20 take (the data table uses the 4–24 min core: 0.62 dB): std 0.73 dB, P95–P5 1.94; window peaks > +6 dB 112 (2.8 %), +10 dB 6 (0.2 %); tone centre median 1197 Hz, P5–P95 1153–1246; drift std 0.27, max–min 1.30 dB; below 40 Hz 0.046 %; Pearson +0.807; balance -0.46 dB. Prefer the published core-section numbers for steadiness; use whole-take numbers only for tone centre/low end, labelled as whole take.
  - Key facts: brown track is very steady (0.48 dB) but the brook is steadier still (0.31 dB); brown has its tone centre about an octave lower (535 vs 1104 Hz) and about 14 times more energy below 40 Hz (0.738 % vs 0.054 %). Shaping to brown lifts the low end, it does not make the sound less even than water. No claim about which is better for sleep or tinnitus.
  - Other brown files the owner measured (origin/video not confirmed, DO NOT publish): BrownNoise_Hood_master (-10.34 dB/oct, centroid 115 Hz), Brown_Z9_A_bed (-5.89 dB/oct, 3.47 dB off a line), BrownRainThunder_Z9_master (a brown + rain + thunder mix, std 1.64 dB).
- [x] 14. (added 2026-12-02, published by hand) What color noise is a mountain stream? We measured it. Slug: /what-color-noise-is-water/
- [x] 13. White vs pink vs brown noise vs water sounds for tinnitus (2026). Slug: /white-pink-brown-noise-vs-water-tinnitus/ — UNBLOCKED 2026-12-02. Compare the four on the same script; brown and water facts are in topic 12 and on /what-color-noise-is-water/ (link, don't repeat tables). YMYL: no claim that one colour treats tinnitus; health statements only from fetched sources; keep the steadiness logic of /best-natural-sounds-for-tinnitus/. Owner's measurements, tools/measure_400ms.py, 2026-12-02, finished masters (17:48 each, 48 kHz stereo):
  - WHITE = the track of video mBQ0TYeE-Ss "White Noise Black Screen No Ads · Bright Mountain Water" (owner confirmed; file White_Z25_master.wav): RMS median -24.99 dBFS, std 0.62 dB, P95–P5 1.91 dB, RMS > median+6 dB: 0; window peaks: max -6.59 dBFS, > +6 dB: 0; tone centre median 8925 Hz (P5–P95 8569–9201); drift std 0.36 dB, max–min 1.27 dB (17 min); below 40 Hz 0.014 %; slope -0.78 dB/oct, 0.34 dB off a straight line (close to white); bands vs 1 kHz: 125 Hz +1.9, 250 +1.3, 500 +1.3, 2k -0.9, 4k -1.7, 8k -2.8; Pearson L/R -0.035 (channels essentially uncorrelated); balance -0.23 dB.
  - PINK = the track of video ZguXT97jyl4 "Pink Noise Black Screen · Real Mountain Water" (owner confirmed; file Pink_Z25_master.wav): RMS median -24.16 dBFS, std 1.03 dB, P95–P5 2.77 dB, RMS > median+6 dB: 11 windows (0.4 %), > +10 dB: 0, loudest window -15.22 dBFS; window peaks > +6 dB: 0; tone centre median 4491 Hz (P5–P95 3434–4729, min 2503); drift std 0.46 dB, max–min 2.03 dB; below 40 Hz 0.209 %; slope -2.64 dB/oct, 0.56 dB off a straight line (close to pink); bands vs 1 kHz: 125 Hz +6.7, 250 +5.0, 500 +3.3, 2k -2.8, 4k -5.7, 8k -8.7; Pearson +0.211; balance +0.17 dB.
  - BROWN = see topic 12 (std 0.48 dB, P95–P5 1.59, no jumps, slope -5.69, tone centre 535 Hz). Its video is NOT confirmed — don't label an embed as the measured brown track.
  - WATER = Mountain Brook (published: 0.31 dB, P95–P5 1.04, no jumps) and Mountain River (published core: 0.62 dB).
  - Key facts: all three noise masters are close to their textbook colour (0.34 / 0.56 / 1.10 dB off a line), while raw water is not (4–5 dB). On steadiness the raw brook (0.31 dB) beats every noise master (white 0.62, brown 0.48, pink 1.03); the pink master is the least even and the only one with level jumps above +6 dB (11 windows). Say this honestly: shaping changes colour, not evenness. Tone centre goes white 8925 > pink 4491 > brook ~1104 > brown 535 Hz.
  - Owner's other white/pink masters (appendix, videos not confirmed, DO NOT publish): several are the same audio at different gain (M18=B18, M20=B20, M23=B23, M24=B24).

## Done
- 2026-10-20: Mountain Brook recording notes — https://nomadechosounds.com/recordings/mountain-brook/
- 2026-10-23: Mountain River recording notes — https://nomadechosounds.com/recordings/mountain-river/
- 2026-10-27: How to use a masking sound at night — https://nomadechosounds.com/how-to-use-masking-sounds-at-night/
- 2026-10-30: How we record water sounds: our field setup — https://nomadechosounds.com/how-we-record-water-sounds/
- 2026-11-03: Best natural sounds for tinnitus (2026) — https://nomadechosounds.com/best-natural-sounds-for-tinnitus/
- 2026-11-06: Brook vs river vs birdsong for sleep (2026) — https://nomadechosounds.com/brook-vs-river-vs-birdsong-sleep/
- 2026-11-10: River sounds for sleep — https://nomadechosounds.com/river-sounds-for-sleep/
- 2026-11-13: Natural white noise made from real water — https://nomadechosounds.com/natural-white-noise-real-water/
- 2026-11-17: Rain sounds for sleeping — https://nomadechosounds.com/rain-sounds-for-sleeping/
- 2026-11-20: Stereo balance in sleep sounds — https://nomadechosounds.com/stereo-balance-sleep-sounds/
- 2026-12-02: What color noise is a mountain stream? — https://nomadechosounds.com/what-color-noise-is-water/
- 2026-12-04: Water vs brown noise (2026) — https://nomadechosounds.com/water-vs-brown-noise/
- 2026-12-08: White vs pink vs brown noise vs water for tinnitus (2026) — https://nomadechosounds.com/white-pink-brown-noise-vs-water-tinnitus/
