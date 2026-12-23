import os
import subprocess as sp
import sys
from pathlib import Path
from resolution import settings

os.chdir(Path(__file__).resolve().parent)
args, width, height, output = settings()
sp.run([sys.executable, 'audio.py', *(['--gemini'] if args.gemini else [])], check=True)
env = dict(os.environ, ASTRA_WIDTH=str(width), ASTRA_HEIGHT=str(height))
temp = output.with_suffix('.partial.mp4')
with sp.Popen(['node', 'scene.cjs'], stdout=sp.PIPE, env=env) as video:
    sp.run(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pixel_format','rgba',
            '-video_size',f'{width}x{height}','-framerate','24','-i','-','-i','mix.wav',
            '-c:v','libx264','-threads','5','-preset','veryfast','-crf','16','-pix_fmt','yuv420p',
            '-c:a','aac','-b:a','192k','-movflags','+faststart',str(temp)],stdin=video.stdout,check=True)
    if video.wait():
        raise RuntimeError('Scene renderer failed')
temp.replace(output)
