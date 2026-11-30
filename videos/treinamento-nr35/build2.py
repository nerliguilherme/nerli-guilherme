import subprocess, os, json, plan2
W = os.path.dirname(os.path.abspath(__file__))
P = os.path.dirname(W)
OUT = '/home/user/nerli-guilherme/videos/treinamento-nr35.mp4'
def run(c):
    r = subprocess.run(c, capture_output=True, text=True)
    if r.returncode: print(r.stderr[-3000:]); raise SystemExit(1)
OUTRO = 3.0
TAG = 'setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709:range=tv'
# 1) base: 3 partes + cartão final
fc = []
for i in range(3):
    fc.append(f'[{i}:v]scale=1080:1920:flags=lanczos,setsar=1,fps=30,format=yuv420p,{TAG}[v{i}];[{i}:a]aresample=48000,aformat=channel_layouts=stereo[a{i}]')
fc.append(f'[3:v]scale=1080:1920,setsar=1,fps=30,format=yuv420p,fade=in:st=0:d=0.35,{TAG}[v3];[4:a]aformat=channel_layouts=stereo[a3]')
fc.append('[v0][a0][v1][a1][v2][a2][v3][a3]concat=n=4:v=1:a=1[v][a]')
run(['ffmpeg', '-y', '-v', 'error', '-i', f'{W}/src2/p1.mov', '-i', f'{W}/src2/p2.mov', '-i', f'{W}/src2/p3.mov',
     '-loop', '1', '-t', str(OUTRO), '-i', f'{W}/ov/outro.png', '-f', 'lavfi', '-t', str(OUTRO), '-i', 'anullsrc=r=48000:cl=stereo',
     '-filter_complex', ';'.join(fc), '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-crf', '14', '-preset', 'fast',
     '-c:a', 'pcm_s16le', f'{W}/seg/base2.mov'])
dur = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f'{W}/seg/base2.mov']))
print('base', dur)
# 2) tópicos + marca d'água
items = [(f'{W}/ov2/ch{i}.png', a, b, 36, 316) for i, (a, b, n, t) in enumerate(plan2.CHAPTERS)]
items += [(f'{W}/ov2/sub{i}.png', a, b, 36, 402) for i, (a, b, t) in enumerate(plan2.SUBS)]
cmd = ['ffmpeg', '-y', '-v', 'error', '-i', f'{W}/seg/base2.mov', '-i', f'{P}/wm/wm.png']
fc = ['[1:v]format=rgba,colorchannelmixer=aa=0.72[wm]', f'[0:v][wm]overlay=56:262:enable=\'lt(t,{dur-OUTRO})\'[b0]']
last = 'b0'
for k, (png, a, b, x, y) in enumerate(items):
    cmd += ['-loop', '1', '-t', str(dur), '-i', png]
    fc.append(f'[{k+2}:v]fps=30,format=rgba,fade=in:st={a}:d=0.35:alpha=1,fade=out:st={b-0.3}:d=0.3:alpha=1[o{k}]')
    fc.append(f"[{last}][o{k}]overlay={x}:{y}:shortest=1:enable='between(t,{a},{b})'[b{k+1}]")
    last = f'b{k+1}'
fc.append(f'[{last}]{TAG}[v]')
fc.append(f'[0:a]loudnorm=I=-14:TP=-1.5,afade=out:st={dur-1.5}:d=1.5[a]')
cmd += ['-filter_complex', ';'.join(fc), '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-crf', '22', '-preset', 'slow',
        '-pix_fmt', 'yuv420p', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', '-color_range', 'tv',
        '-c:a', 'aac', '-b:a', '160k', '-movflags', '+faststart', OUT]
run(cmd); print('ok')
