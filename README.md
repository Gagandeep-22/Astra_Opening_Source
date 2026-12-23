# Astra opening

Use Node.js, FFmpeg, Python and uv. In the extracted folder run

    npm.cmd install
    uv run --with numpy --with scipy build.py

This uses free Flite audio. The seven content-keyed clips work offline. For new lines install an FFmpeg build with the flite filter. Edit spoken lines in audio.py and speech bubbles in scene.cjs together. The cache follows text and voice changes.

Only after the full episode is approved, put GEMINI_API_KEY in environment/.env locally and run

    uv run --env-file environment/.env --with numpy --with scipy --with google-genai build.py --gemini

This uses Gemini quota for missing takes. Final takes are cached in voices/ by model, text, direction and voice. Review line timing after switching voices.

## Obscure reveal

The standard build outputs Astra_Opening_v3.mp4 and needs no Blender installation. It retains Zeno's original turn, then plays the new reveal after "Your turn." The dialogue durations drive the reveal, landing, and reaction cues. Mouth poses are approximate.

The optional editable scene Obscure_Astra.blend uses frames 1–54 at 12 fps. Render the 512 × 512 transparent PNG sequence to motion/ and run `node pack.cjs motion` to refresh the six WebP sheets before rebuilding. Keep the filename format 0001.png through 0054.png. The 24 fps compositor holds each Blender pose for two frames during the laptop movement.

## Full showcase draft

In PowerShell at the repository root, with Node.js, FFmpeg, Python and uv installed, run

    npm.cmd install
    uv run episode.py

This writes Astra_Showcase_Draft.mp4. The renderer uses the existing Astra_Opening_v3.mp4 when present. If missing, it builds the opening first. Rebuild the opening manually after editing its source. The example Gemini command above only applies to the opening. Keep this draft on local voices until picture approval.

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
