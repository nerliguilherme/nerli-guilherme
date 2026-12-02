import subprocess, os
W = os.path.dirname(os.path.abspath(__file__))
S = os.path.dirname(W)
OUT = '/home/user/nerli-guilherme/videos/reels-placa-acm-3d-ts-lazer.mp4'
TAG = 'setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709:range=tv'
def run(c):
    r = subprocess.run(c, capture_output=True, text=True)
    if r.returncode: print(r.stderr[-3000:]); raise SystemExit(1)
V = 19.3667; END = 3.0; dur = V + END
SUBS = [(0.4, 4.2), (4.5, 8.0), (8.3, 12.0), (12.3, 16.3), (16.6, V - 0.1)]
items = [(f'{W}/ov2/chip.png', 0.2, V - 0.1, 36, 316)] + [(f'{W}/ov2/sub{i}.png', a, b, 36, 402) for i, (a, b) in enumerate(SUBS)]
cmd = ['ffmpeg', '-y', '-v', 'error', '-i', f'{W}/src/novo.mov', '-loop', '1', '-t', str(END), '-i', f'{W}/ov/end.png',
       '-f', 'lavfi', '-t', str(END), '-i', 'anullsrc=r=48000:cl=stereo', '-i', f'{S}/wm/wm.png']
fc = [f'[0:v]scale=1080:1920,setsar=1,fps=30,format=yuv420p,{TAG}[v0];[1:v]scale=1080:1920,setsar=1,fps=30,format=yuv420p,fade=in:st=0:d=0.3:color=white,{TAG}[v1]',
      f'[0:a]aresample=48000,aformat=channel_layouts=stereo,afade=out:st={V-1.8}:d=1.8[a0]',
      '[v0][a0][v1][2:a]concat=n=2:v=1:a=1[b][a]',
      '[3:v]format=rgba,colorchannelmixer=aa=0.72[wm]', f"[b][wm]overlay=56:262:enable='lt(t,{V})'[c0]"]
last = 'c0'
for k, (png, a, b, x, y) in enumerate(items):
    cmd += ['-loop', '1', '-t', str(dur), '-i', png]
    fc.append(f'[{k+4}:v]fps=30,format=rgba,fade=in:st={a}:d=0.35:alpha=1,fade=out:st={b-0.3}:d=0.3:alpha=1[o{k}]')
    fc.append(f"[{last}][o{k}]overlay={x}:{y}:shortest=1:enable='between(t,{a},{b})'[c{k+1}]")
    last = f'c{k+1}'
fc.append(f'[{last}]{TAG}[v]')
cmd += ['-filter_complex', ';'.join(fc), '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-crf', '18', '-preset', 'slow',
        '-pix_fmt', 'yuv420p', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', '-color_range', 'tv',
        '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', OUT]
run(cmd); print('ok')
