import subprocess
W='/tmp/claude-0/s/955258126738/scratchpad/f3d';U='/root/.claude/uploads/ee49a119-f83d-5604-abac-649049405974'
V1=U+'/a62e0079-copy_172BE7AA-F581-4349-BBAD-46AE88732DBC.mov';V2=U+'/17c554bc-copy_172BE7AA-F581-4349-BBAD-46AE88732DBC.mov';RC=U+'/a71b3510-ScreenRecording_12-11-2026_19-24-54_1.mov'
TAG='setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709:range=tv'
def run(c):
  r=subprocess.run(c,capture_output=True,text=True)
  if r.returncode: print(r.stderr[-2500:]); raise SystemExit(1)
Z='crop=810:1440:135:230,'
SEG=[(V1,0.0,4.4,Z),(V2,2.0,2.4,Z),(V2,6.0,2.1,Z),(RC,2.0,3.4,'crop=1170:2080:0:145,'),(RC,12.4,2.2,'crop=1170:2080:0:145,'),(V1,13.5,1.6,Z)]
parts=[]
for i,(f,ss,d,cr) in enumerate(SEG):
  o=f'{W}/s{i}.mp4'
  run(['ffmpeg','-v','error','-y','-ss',str(ss),'-t',str(d),'-i',f,'-vf',f'{cr}scale=1080:1920:flags=lanczos,setsar=1,fps=30,format=yuv420p,{TAG}','-an','-c:v','libx264','-crf','14','-preset','fast','-r','30',o]);parts.append(o)
run(['ffmpeg','-v','error','-y','-loop','1','-t','3.5','-i',f'{W}/end.png','-vf',f'scale=1080:1920,setsar=1,fps=30,format=yuv420p,fade=in:st=0:d=0.3:color=white,{TAG}','-c:v','libx264','-crf','14','-preset','fast','-r','30',f'{W}/s9.mp4']);parts.append(f'{W}/s9.mp4')
open(f'{W}/list.txt','w').write(''.join(f"file '{p}'\n" for p in parts))
run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'{W}/list.txt','-c','copy',f'{W}/base.mp4'])
dur=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'{W}/base.mp4']));print('dur',dur)
ENDT=dur-3.5
items=[(f'{W}/chip.png',0.2,ENDT-0.05,56,330)]+[(f'{W}/sub{i}.png',a,b,56,430) for i,(a,b) in enumerate([(0.4,4.2),(4.6,6.7),(6.9,8.8),(9.0,14.3),(14.6,15.95)])]
cmd=['ffmpeg','-v','error','-y','-i',f'{W}/base.mp4','-i',f'{W}/wm.png','-i',f'{W}/narr.mp3','-i','/home/user/nerli-guilherme/videos/trilhas/trilha-neon-A.mp3']
fc=[f"[1:v]format=rgba,colorchannelmixer=aa=0.85[w];[0:v][w]overlay=56:262:enable='lt(t,{ENDT})'[c0]"]
last='c0'
for k,(png,a,b,x,y) in enumerate(items):
  cmd+=['-loop','1','-t',str(dur),'-i',png]
  fc.append(f'[{k+4}:v]fps=30,format=rgba,fade=in:st={a}:d=0.3:alpha=1,fade=out:st={b-0.25}:d=0.25:alpha=1[o{k}]')
  fc.append(f"[{last}][o{k}]overlay={x}:{y}:shortest=1:enable='between(t,{a},{b})'[c{k+1}]");last=f'c{k+1}'
fc.append(f'[{last}]{TAG}[v]')
fc.append('[2:a]adelay=300|300,aresample=48000,aformat=channel_layouts=stereo,volume=1.6,asplit=2[nv][sc]')
fc.append(f'[3:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:{dur},volume=0.35[mu]')
fc.append('[mu][sc]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=400[md]')
fc.append(f'[md][nv]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5,afade=out:st={dur-1.5}:d=1.5[a]')
cmd+=['-filter_complex',';'.join(fc),'-map','[v]','-map','[a]','-t',str(dur),'-c:v','libx264','-crf','18','-preset','slow','-pix_fmt','yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-color_range','tv','-c:a','aac','-b:a','192k','-movflags','+faststart','/home/user/nerli-guilherme/videos/reels-fachada-3d-link.mp4']
run(cmd);print('ok')
