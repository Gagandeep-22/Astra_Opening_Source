"""Optional Manim CE integration. Run audio.py first. Render at 24 fps."""
from manim import Scene, ImageMobject, config
from pathlib import Path
import subprocess as sp
import json, math, numpy as np
ROOT=Path(__file__).resolve().parent
class AstraOpening(Scene):
    def construct(self):
        self.add_sound(str(ROOT/'mix.wav'))
        total=math.ceil(json.loads((ROOT/'timing.json').read_text())['end']*24)
        with sp.Popen(['node','scene.cjs'],cwd=ROOT,stdout=sp.PIPE) as frames:
            for _ in range(total):
                buf=frames.stdout.read(1280*720*4)
                if len(buf)!=1280*720*4:
                    raise RuntimeError('Incomplete RGBA frame')
                pic=ImageMobject(np.frombuffer(buf,np.uint8).reshape(720,1280,4).copy())
                pic.set_width(config.frame_width)
                self.add(pic)
                self.wait(1/24, frozen_frame=True)
                self.remove(pic)
            if frames.wait():raise RuntimeError('Renderer failed')
