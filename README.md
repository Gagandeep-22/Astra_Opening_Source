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
