# Astra opening

Use Node.js, FFmpeg, Python and uv. In the extracted folder run

    npm.cmd install
    uv run --with numpy --with scipy build.py

This uses free Flite audio. The revised opening question is synthesized locally on first use. Windows can also use installed System.Speech voices. Edit spoken lines in audio.py and speech bubbles in scene.cjs together. The cache follows text and voice changes.

Only after the full episode is approved, put GEMINI_API_KEY in environment/.env locally and run

    uv run --env-file environment/.env --with numpy --with scipy --with google-genai build.py --gemini

This uses Gemini quota for missing takes. Final takes are cached in voices/ by model, text, direction and voice. Review line timing after switching voices.

## Obscure reveal

The standard build outputs Astra_Opening_v4.mp4 and needs no Blender installation. It retains Zeno's original turn, then plays the new reveal after "Your turn." The dialogue durations drive the reveal, landing, and reaction cues. Mouth poses are approximate.

The optional editable scene Obscure_Astra.blend uses frames 1–54 at 12 fps. Render the 512 × 512 transparent PNG sequence to motion/ and run `node pack.cjs motion` to refresh the six WebP sheets before rebuilding. Keep the filename format 0001.png through 0054.png. The 24 fps compositor holds each Blender pose for two frames during the laptop movement.

## Full showcase draft

In PowerShell at the repository root, with Node.js, FFmpeg, Python and uv installed, run

    npm.cmd install
    uv run episode.py

This writes Astra_Showcase_v3.mp4. The renderer uses the existing Astra_Opening_v4.mp4 when present. If missing, it builds the opening first. Rebuild the opening manually after editing its source. The example Gemini command above only applies to the opening. Keep this draft on local voices until picture approval.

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
| 0:40–1:57 | Game titles, credits and mechanics | The [YC gallery](https://astra-games.ycombinator.com/) and the three game listings above attribute these projects to their creators. The scenes dramatize each premise. |
| 1:58–3:00 | Historical and 3D scenes | The National Park Service documents the pool count, fire and demolition. Shameem reports how Astra located research material. Kotrys reports his use of Three.js. |
| 3:00–3:54 | Rally, sound and overhead review | OpenAI describes a synthetic rally, a single camera angle and an estimated 3D trajectory. The close call is our own example. [ITF Rules of Tennis 2026, Rule 12](https://www.itftennis.com/media/7221/2026-rules-of-tennis-english.pdf#page=10) governs contact with the relevant line. The 12× inset enlarges our simulated contact mark. |
| 3:54–5:37 | Label, graphics and engineering | OpenAI attributes the fast label example to Higgsfield and the chip feedback to AMD. The shader translator is an early tester report. [Apple's fragment shader documentation](https://developer.apple.com/documentation/scenekit/scnprogram/fragmentfunctionname) supports the explanation of pixel color. The mounting plate illustrates a documented capability. |
| 5:37–6:52 | Persistent mode and video walkthrough | The shader repair is hypothetical. The unsolicited explanation video is a tester's account in the launch article. |
| 6:52–7:39 | Benchmark and launch access | KernelGen 1P rose from 60.8% to 76.5% in OpenAI's evaluation. The announcement explicitly associates the 24-hour allowance with a separate math evaluation, so this cut omits a time limit for KernelGen. Access refers to launch announcements. |
| 7:39–8:23 | Production credit and callback | The production credit acknowledges assistance with this episode. The imaginary replay and ramen finish are original jokes. |
