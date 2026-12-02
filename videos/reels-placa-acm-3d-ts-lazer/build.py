import subprocess, os
W = os.path.dirname(os.path.abspath(__file__))
S = os.path.dirname(W)
OUT = '/home/user/nerli-guilherme/videos/reels-placa-acm-3d-ts-lazer.mp4'
TM = ('zscale=tin=arib-std-b67:pin=bt2020:min=bt2020nc:t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,'
      'tonemap=mobius:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p')
TAG = 'setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709:range=tv'
ENC = ['-c:v', 'libx264', '-crf', '14', '-preset', 'fast', '-pix_fmt', 'yuv420p', '-r', '30', '-an']
def run(c):
    r = subprocess.run(c, capture_output=True, text=True)
    if r.returncode: print(r.stderr[-3000:]); raise SystemExit(1)
SEGS = [('v73', 0.3, 3.0, True), ('v70', 3.5, 4.0, False), ('v71', 6.5, 4.0, False), ('v71', 12.5, 3.0, False)]
parts = []
for i, (src, ss, d, zoom) in enumerate(SEGS):
    z = f",zoompan=z='1+0.0016*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30" if zoom else ''
    vf = f'{TM},scale=1080:1920:flags=lanczos,setsar=1{z},fps=30'
    cap = f'{W}/ov/cap{i}.png'
    fc = f"[0:v]{vf}[v];[1:v]fps=30,format=rgba,fade=in:st=0.15:d=0.35:alpha=1,fade=out:st={d-0.3}:d=0.3:alpha=1[c];[v][c]overlay=0:0:shortest=1,{TAG}[o]"
    out = f'{W}/seg/s{i}.mp4'
    run(['ffmpeg', '-y', '-v', 'error', '-ss', str(ss), '-t', str(d), '-i', f'{W}/src/{src}.mov',
         '-loop', '1', '-t', str(d), '-i', cap, '-filter_complex', fc, '-map', '[o]', *ENC, out]); parts.append(out)
# foto inteira com fundo desfocado
d = 3.0
fc = (f"[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=40:2,eq=brightness=-0.08[bg];"
      f"[0:v]scale=1080:-2[fg];[bg][fg]overlay=0:(H-h)/2,format=yuv420p,"
      f"zoompan=z='1+0.0012*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={int(d*30)}:s=1080x1920:fps=30[v];"
      f"[1:v]fps=30,format=rgba,fade=in:st=0.15:d=0.35:alpha=1,fade=out:st={d-0.3}:d=0.3:alpha=1[c];[v][c]overlay=0:0:shortest=1,{TAG}[o]")
run(['ffmpeg', '-y', '-v', 'error', '-loop', '1', '-t', str(d), '-i', f'{W}/src/foto.jpg', '-loop', '1', '-t', str(d), '-i', f'{W}/ov/cap4.png',
     '-filter_complex', fc, '-map', '[o]', *ENC, f'{W}/seg/s4.mp4']); parts.append(f'{W}/seg/s4.mp4')
d = 3.5
run(['ffmpeg', '-y', '-v', 'error', '-loop', '1', '-t', str(d), '-i', f'{W}/ov/end.png',
     '-vf', f'scale=1080:1920,setsar=1,fps=30,format=yuv420p,fade=in:st=0:d=0.3:color=white,{TAG}', *ENC, f'{W}/seg/s5.mp4'])
parts.append(f'{W}/seg/s5.mp4')
open(f'{W}/seg/list.txt', 'w').write(''.join(f"file '{p}'\n" for p in parts))
run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', f'{W}/seg/list.txt', '-c', 'copy', f'{W}/seg/base.mp4'])
dur = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f'{W}/seg/base.mp4']))
run(['python3', f'{S}/nr35/music.py', f'{W}/music.wav', str(dur)])
end_t = dur - 3.5
run(['ffmpeg', '-y', '-v', 'error', '-i', f'{W}/seg/base.mp4', '-i', f'{S}/wm/wm.png', '-i', f'{W}/music.wav',
     '-filter_complex', f"[1:v]format=rgba,colorchannelmixer=aa=0.72[w];[0:v][w]overlay=56:262:enable='lt(t,{end_t})',{TAG}[v];"
     f"[2:a]loudnorm=I=-14:TP=-1.5,afade=out:st={dur-1.5}:d=1.5[a]",
     '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-crf', '18', '-preset', 'slow', '-pix_fmt', 'yuv420p',
     '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', '-color_range', 'tv',
     '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', OUT])
print('ok', dur)
