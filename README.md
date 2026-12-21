# Astra opening • first reveal

Run commands inside this folder. Install Node.js, Python and FFmpeg with libx264. The preview uses temporary Flite voices. The four included scratch recordings make offline rerenders possible without Flite. Nunito is the preferred installed font.

    npm install @napi-rs/canvas
    python -m pip install numpy scipy
    python build.py

For channel dialogue, install google-genai and supply GEMINI_API_KEY in the local environment. Running the next command uses your Gemini quota for missing lines. It caches Achird and Leda takes in voices/0.wav through 3.wav. Remove one take to regenerate it. You can also supply four recorded mono 16-bit WAV files there to bypass generation.

    python -m pip install google-genai
    python build.py --gemini

Check each voice take before release. The script uses audio duration for line timing. Fine-tune the hit offset in audio.py if the word “this” lands early or late. There is no phoneme sync. The keyboard sounds and punctuation indicate Obscure's reaction. His original hand-on-cheek drawing is kept intact.

scene.cjs composites the two original PNGs with 84 transparent Blender frames. For changes to Zeno's motion, open Astra_Zeno_Turn.blend and render animation to //turn/zeno_ with RGBA PNG at 24 fps. The square frames are scaled automatically. The saved Blender settings are higher quality than the preview.

Optional Manim CE integration after building the audio and timing files

    manim --disable_caching -r 1280,720 --fps 24 opening.py AstraOpening

The wrapper streams the same composite into a Manim scene. Only the direct FFmpeg build was tested. For later scenes, append your animations after the frame loop. Obscure's 3D reveal and laptop movement belong to the following shot.
