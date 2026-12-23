import subprocess as sp,sys
output='Astra_Opening_Gemini.mp4' if '--gemini' in sys.argv else 'Astra_Opening_v4.mp4'
sp.run([sys.executable,'audio.py',*sys.argv[1:]],check=True)
with sp.Popen(['node','scene.cjs'],stdout=sp.PIPE) as video:
 sp.run(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pixel_format','rgba','-video_size','1280x720','-framerate','24','-i','-','-i','mix.wav','-c:v','libx264','-crf','16','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',output],stdin=video.stdout,check=True)
 if video.wait():raise RuntimeError('Scene renderer failed')
