import subprocess, os, plan
W = os.path.dirname(os.path.abspath(__file__))
os.makedirs(W + '/seg', exist_ok=True)
ENC = ['-c:v', 'libx264', '-crf', '16', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-r', '30',
       '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', '-color_range', 'tv',
       '-c:a', 'pcm_s16le', '-ar', '48000', '-ac', '2']
def run(c):
    r = subprocess.run(c, capture_output=True, text=True)
    if r.returncode: print(r.stderr[-2000:]); raise SystemExit(1)
parts = []
def still(name, dur):
    out = f'{W}/seg/{name}.mov'
    run(['ffmpeg', '-y', '-v', 'error', '-loop', '1', '-t', str(dur), '-i', f'{W}/ov/{name}.png',
         '-f', 'lavfi', '-t', str(dur), '-i', 'anullsrc=r=48000:cl=stereo',
         '-filter_complex', f'[0:v]scale=1080:1920,setsar=1,fps=30,format=yuv420p,fade=out:st={dur-0.25}:d=0.25[v]' if name == 'intro'
         else f'[0:v]scale=1080:1920,setsar=1,fps=30,format=yuv420p,fade=in:st=0:d=0.3[v]',
         '-map', '[v]', '-map', '1:a', *ENC, out])
    parts.append(out)
still('intro', plan.INTRO)
prev = None
for i, (src, a, b, ch, caps) in enumerate(plan.SEGS):
    d = round(b - a, 3)
    cmd = ['ffmpeg', '-y', '-v', 'error', '-ss', str(a), '-t', str(d), '-i', f'{W}/src/{src}.mov',
           '-loop', '1', '-t', str(d), '-i', f'{W}/ov/chip{ch}.png']
    for j in range(len(caps)):
        cmd += ['-loop', '1', '-t', str(d), '-i', f'{W}/ov/cap{i}_{j}.png']
    fc = [f'[0:v]scale=1080:1920:flags=lanczos,setsar=1,fps=30,format=yuv420p,setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709:range=tv[v0]']
    chipf = 'fade=in:st=0:d=0.3:alpha=1' if ch != prev else 'null'
    fc.append(f'[1:v]fps=30,format=rgba,{chipf}[ch]')
    fc.append('[v0][ch]overlay=0:0:shortest=1[v1]')
    last = 'v1'
    for j, (t0, _) in enumerate(caps):
        t1 = caps[j + 1][0] if j + 1 < len(caps) else d
        fi = 0.3 if (j > 0 or i == 0 or caps is not None) else 0
        fo = 0.25 if t1 < d or True else 0
        fc.append(f'[{j+2}:v]fps=30,format=rgba,fade=in:st={t0}:d=0.3:alpha=1,fade=out:st={max(t0+0.3, t1-0.25)}:d=0.25:alpha=1[c{j}]')
        fc.append(f"[{last}][c{j}]overlay=0:0:shortest=1:enable='between(t,{t0},{t1})'[w{j}]")
        last = f'w{j}'
    fc.append(f'[0:a]aresample=48000,afade=in:st=0:d=0.04,afade=out:st={d-0.04}:d=0.04[a]')
    cmd += ['-filter_complex', ';'.join(fc), '-map', f'[{last}]', '-map', '[a]', *ENC, f'{W}/seg/s{i:02d}.mov']
    run(cmd); parts.append(f'{W}/seg/s{i:02d}.mov'); prev = ch
    print('ok', i, d)
still('outro', plan.OUTRO)
open(f'{W}/seg/list.txt', 'w').write(''.join(f"file '{p}'\n" for p in parts))
run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', f'{W}/seg/list.txt', '-c', 'copy', f'{W}/seg/all.mov'])
print('concat ok')
