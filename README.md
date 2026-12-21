# Astra opening

Use Node.js, FFmpeg, Python and uv. In the extracted folder run

    npm.cmd install
    uv run --with numpy --with scipy build.py

This uses free Flite audio. The four content-keyed clips work offline. For new lines install an FFmpeg build with the flite filter. Edit spoken lines in audio.py and speech bubbles in scene.cjs together. The cache follows text and voice changes.

Only after the full episode is approved, put GEMINI_API_KEY in environment/.env locally and run

    uv run --env-file environment/.env --with numpy --with scipy --with google-genai build.py --gemini

This uses Gemini quota for missing takes. Final takes are cached in voices/ by model, text, direction and voice. Review line timing after switching voices.
