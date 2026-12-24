# GPT-6.3 Astra showcase

## Full episode with Gemini voices

Use PowerShell at the repository root. Install Python, uv, Node.js and FFmpeg. Copy the template only if you have no existing key file.

    npm.cmd install
    New-Item -ItemType Directory -Force environment | Out-Null
    if (!(Test-Path environment/.env)) { Copy-Item .env.example environment/.env }

Set `GEMINI_API_KEY` in `environment/.env` using your local editor. The environment folder, WAV cache and rendered movies are ignored by Git. Keep the key private. Run

    uv run --env-file environment/.env episode.py --gemini

This creates **Astra_Showcase_Final.mp4** at **3840 × 2160, 24 fps** with Achird as Obscure and Leda as Zeno Sensei. The final build uses [Gemini 3.8 Flash TTS](https://ai.google.dev/gemini-api/docs/speech-generation) via the v1beta Interactions REST API. It rebuilds the opening as Astra_Opening_Gemini_2160p.mp4 and times both sections to the actual speech. Drafts stay separate. Review the finished timing and pronunciations before publishing.

A fresh build sends seven opening lines and 115 episode lines individually. Each uncached take uses Gemini quota and may incur charges. Requests include only the spoken text and voice instructions. The cache in voices/ uses the model, voice, text and direction. If quota runs out, wait for it to reset and rerun the same command. Completed takes are reused. For a retake, remove just the WAV printed alongside that line and rebuild. Do not delete the whole cache unless you intend to regenerate every line.

## Resolution

The default Gemini build uses YouTube 4K (3840 × 2160). Offline previews default to 1280 × 720. Use `--height 2160` for an offline 4K render, or `--height 2190` for an optional 3894 × 2190 export with an almost identical aspect ratio. The voice cache is independent of resolution.

    uv run episode.py --height 2160 --check
    uv run episode.py --height 2160

The first command tests every cue at 4K and saves small review images. The second writes Astra_Showcase_v6_2160p.mp4. The renderer draws text, diagrams and layout at the output size. Character sprites scale from the original Blender frames and retain the detail available in those assets. The opening has a separate cache for each size. Rendering 4K takes longer than 720p. Close the previous video in your player before rebuilding on Windows.

## Opening only

    uv run --with numpy --with scipy build.py

The opening defaults to offline voices. Edit spoken lines in audio.py and speech bubbles in scene.cjs together.

## Obscure reveal

The standard build outputs Astra_Opening_v6.mp4 and needs no Blender installation. It retains Zeno's original turn, then plays the new reveal after "Your turn." The dialogue durations drive the reveal, landing, and reaction cues. Mouth poses are approximate.

The optional editable scene Obscure_Astra.blend uses frames 1–54 at 12 fps. Render the 512 × 512 transparent PNG sequence to motion/ and run `node pack.cjs motion` to refresh the six WebP sheets before rebuilding. Keep the filename format 0001.png through 0054.png. The 24 fps compositor holds each Blender pose for two frames during the laptop movement.

## Full showcase draft

In PowerShell at the repository root, with Node.js, FFmpeg, Python and uv installed, run

    npm.cmd install
    uv run episode.py

This writes Astra_Showcase_v6.mp4. The renderer uses the existing Astra_Opening_v6.mp4 when present. If missing, it builds the opening first. Rebuild the opening manually after editing its source. The draft command never calls Gemini.

Edit dialogue.txt to change speech and captions together. Scene headers contain the animation key, display title and source. Keep the scene order and line counts when revising wording because visual cues use line indices. The estimated chapter times assume a 21-second opening. The additional scenes use 12 animation frames per second held at 24 fps.

- Run `uv run episode.py --time` to synthesize missing lines and print chapter starts.
- Run `uv run episode.py --check` to test one frame per line and write scene previews in .episode/.
- FFmpeg with Flite gives the reference draft voices. Check with `ffmpeg -filters | Select-String flite`. Windows PowerShell and installed System.Speech voices provide a fallback with different timing. Use English voices. Install DejaVu Sans Bold to match the review render.
- Draft clips and previews stay in .episode/. Delete that folder to regenerate the speech cache.

## Episode sources

All animated panels are original explanatory sketches. The layouts, race, court coordinates, sound cues, chip question and shader debugging exercise are illustrative. The historical sketch is schematic. It does not establish the original building dimensions.

- [Midnight Ramen by Rishi Kenchannavar](https://astra-games.ycombinator.com/g/midnight-ramen-rl) and [Formula Drip by Katherine Bernstein](https://astra-games.ycombinator.com/g/formula-drip-fz) show the game premises and link to playable projects.
- [Sharif Shameem on Sutro Baths](https://astra-games.ycombinator.com/g/sutro-baths-7j) describes the Blender reconstruction and source material. The creator's account is the basis for the research process.
- [Temple of Light by Bartosz Kotrys](https://astra-games.ycombinator.com/g/temple-of-light-ud) describes the Three.js scene, daylight control and gong.
- [OpenAI launch article](https://openai.com/index/introducing-gpt-6-3-astra/) covers the synthetic rally, shader translation tool, AMD feedback, persistent mode, internal KernelGen 1P evaluation and launch availability. The 15.7-point difference is 76.5 minus 60.8. The results apply to that specific evaluation.

## Fact check for the second cut

- [OpenAI's announcement](https://openai.com/index/introducing-gpt-6-3-astra/) uses GPT-6.3 Astra. The opening uses the short form 6.3 Astra, in both the caption and the voice line.
- [Aarav Iyer's Bridge-e-oo](https://astra-games.ycombinator.com/g/bridge-e-oo-gu) includes a budget and a school bus crossing. The bicycle is Obscure's suggestion. The bridge geometry is an illustration.
- [National Park Service history](https://www.nps.gov/goga/learn/photosmultimedia/now-and-then.htm) records seven pools and a June 1966 fire during demolition. The seven rectangles show the count only. The reconstruction workflow comes from Sharif's creator account.
- The launch article's Higgsfield statement concerns fast camera movement past a product label. Lefty's Lemonade and the replay are our own illustration. The tennis input in OpenAI's demo was AI-generated. The illustrated line call has no bearing on real match officiating.
- OpenAI lists conversion of 3D models into technical drawings. The mounting plate is an example invented for this episode. A Ramp Inspect tester reported an unrequested video explaining a solution. The plate animation illustrates the idea and does not reproduce the benchmark task.
- The final race, third drop and sponsor are fictional callbacks. The real Formula Drip listing describes a race between two drops.

## Third cut review

Review times below refer to the local Flite draft. Other voices may change the timing.

| Time | What to check | Evidence and scope |
| --- | --- | --- |
| 0:40–2:00 | Game titles, credits and mechanics | The [YC gallery](https://astra-games.ycombinator.com/) and the three game listings above attribute these projects to their creators. The scenes dramatize each premise. |
| 2:00–3:05 | Historical and 3D scenes | The National Park Service documents the pool count, fire and demolition. Shameem reports how Astra located research material. Kotrys reports his use of Three.js. |
| 3:05–4:00 | Rally, sound and overhead review | OpenAI describes a synthetic rally, a single camera angle and an estimated 3D trajectory. The close call is our own example. [ITF Rules of Tennis 2026, Rule 12](https://www.itftennis.com/media/7221/2026-rules-of-tennis-english.pdf#page=10) governs contact with the relevant line. The 12× inset enlarges our simulated contact mark. |
| 4:00–5:43 | Label, graphics and engineering | OpenAI attributes the fast label example to Higgsfield and the chip feedback to AMD. The shader translator is an early tester report. [Apple's fragment shader documentation](https://developer.apple.com/documentation/scenekit/scnprogram/fragmentfunctionname) supports the explanation of pixel color. The mounting plate illustrates a documented capability. |
| 5:43–6:58 | Persistent mode and video walkthrough | The shader repair is hypothetical. The unsolicited explanation video is a tester's account in the launch article. |
| 6:58–7:44 | Benchmark and launch access | KernelGen 1P rose from 60.8% to 76.5% in OpenAI's evaluation. The announcement explicitly associates the 24-hour allowance with a separate math evaluation, so this cut omits a time limit for KernelGen. Access refers to launch announcements. |
| 7:44–8:27 | Production credit and callback | The production credit acknowledges assistance with this episode. The imaginary replay and ramen finish are original jokes. |
| 8:27–8:35 | Subscribe | Add the channel element over the centre circle in YouTube Studio. |


## Fourth cut review

The side replay ends the court at the same baseline as the overhead view. The ball rests above the surface and its orange contact mark overlaps the white paint by one illustration unit. The inset enlarges that same mark. The normal-speed illustration and replay are our own teaching example. The chapter times above apply to the local preview, and will move with the Gemini performances.

## Sutro Baths interior

The seven-pool schematic and the moving interior are original explanatory illustrations. The plan shows a simplified arrangement to help viewers follow the switch to a view along the hall. The projection in sutro.py uses illustrative proportions. The [historical interior view in the Library of Congress collection](https://tile.loc.gov/storage-services/service/gdc/gdclccn/tm/p9/10/01/33/8/tmp91001338/tmp91001338.pdf#page=10) informed the repeating trusses, glazed roof and galleries. The marked corner is a hypothetical example of incomplete evidence. No measured dimensions or exact historical floor plan are implied.

## Fifth cut artwork

The preview uses the original transformation, host designs and dialogue. The shared drawing functions in episode.py scale illustrations.py and sutro.py to the requested output resolution. Keep all three files together. Scene keys and dialogue cue numbers drive changes such as the bus crossing, slow label replay, tennis review and mirrored skyline. The skyline, can design, hardware layout and story details are original teaching illustrations.

## V6 performance and end screen

Five revised lines introduce the project creators. The game credits follow the YC gallery. [Sharif Shameem’s bio](https://sharif.io/) confirms that he founded Lexica. [Quesma’s team page](https://quesma.com/about/) lists Bartosz Kotrys as an engineer. With a complete V5 voice cache and the same model and voice settings, only those five lines need new Gemini takes.

Keep performance.py and speech_motion.py alongside episode.py. Each pair in CUES controls Obscure and Zeno in that order, one pair per line. Mouth openings follow the volume of each individual speech recording. The opening also uses this data for Zeno’s two lines. This is approximate speech animation, without phoneme recognition.

The eight-second end card follows the farewell. In YouTube Studio add a Subscribe end screen element for the last eight seconds and centre it on the circular code badge. The animation itself cannot create a clickable subscription link.
