import numpy as np, wave, sys
SR = 48000
DUR = float(sys.argv[2])
BPM = 100.0
beat = 60 / BPM
bar = 4 * beat
N = int(SR * (DUR + 1))
L = np.zeros(N); R = np.zeros(N)
def f(m): return 440 * 2 ** ((m - 69) / 12)
# C - G - Am - F (com 7as suaves)
prog = [[48, 55, 60, 64, 67], [43, 50, 59, 62, 67], [45, 52, 60, 64, 69], [41, 48, 57, 60, 64]]
def add(sig, start, pan=0.0):
    i = int(start * SR); j = min(N, i + len(sig))
    if i >= N: return
    s = sig[:j - i]
    L[i:j] += s * (1 - pan) ; R[i:j] += s * (1 + pan)
def lp(x, a):
    y = np.zeros_like(x); acc = 0.0
    for k in range(len(x)):
        acc += a * (x[k] - acc); y[k] = acc
    return y
def pad(notes, d):
    t = np.arange(int(d * SR)) / SR
    s = np.zeros_like(t)
    for m in notes[1:]:
        for det in (-0.12, 0.12):
            ph = 2 * np.pi * f(m + det / 12 * 0) * (1 + det / 100) * t
            s += 0.5 * np.sin(ph) + 0.18 * np.sin(2 * ph) + 0.08 * np.sin(3 * ph)
    env = np.minimum(1, t / 0.6) * np.minimum(1, (d - t) / 0.5)
    return s * env * 0.035
def pluck(m, d=0.6):
    t = np.arange(int(d * SR)) / SR
    ph = 2 * np.pi * f(m) * t
    return (np.sin(ph) + 0.35 * np.sin(2 * ph) + 0.12 * np.sin(3 * ph)) * np.exp(-t * 7) * 0.09 * np.minimum(1, t / 0.004)
def bass(m, d):
    t = np.arange(int(d * SR)) / SR
    ph = 2 * np.pi * f(m - 12) * t
    return (np.sin(ph) + 0.25 * np.sin(2 * ph)) * np.exp(-t * 1.6) * 0.16 * np.minimum(1, t / 0.01)
def kick():
    t = np.arange(int(0.35 * SR)) / SR
    fr = 50 + 90 * np.exp(-t * 30)
    return np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.exp(-t * 9) * 0.32
rng = np.random.default_rng(3)
def hat():
    t = np.arange(int(0.08 * SR)) / SR
    n = rng.standard_normal(len(t)); n = n - lp(n, 0.25)
    return n * np.exp(-t * 60) * 0.03
def clap():
    t = np.arange(int(0.2 * SR)) / SR
    n = rng.standard_normal(len(t)); n = n - lp(n, 0.08)
    return n * np.exp(-t * 22) * 0.05
K, H, C = kick(), hat(), clap()
nb = int(DUR / bar) + 2
arp = [2, 3, 4, 3, 2, 4, 3, 4]
for b in range(nb):
    t0 = b * bar; ch = prog[b % 4]
    add(pad(ch, bar + 0.4), t0)
    add(bass(ch[0], bar * 0.5), t0); add(bass(ch[0], bar * 0.5), t0 + bar * 0.5)
    for k in range(8):
        if b >= 1: add(pluck(ch[arp[k]] + 12, 0.7), t0 + k * beat / 2, pan=0.35 if k % 2 else -0.35)
    if b >= 2:
        for k in range(4):
            if k in (0, 2): add(K, t0 + k * beat)
            if k in (1, 3) and b >= 4: add(C, t0 + k * beat)
            add(H, t0 + k * beat + beat / 2, pan=0.4)
# eco simples
d = int(0.36 * SR)
L[d:] += 0.22 * R[:-d]; R[d:] += 0.22 * L[:-d]
t = np.arange(N) / SR
fade = np.minimum(1, t / 1.5) * np.clip((DUR - t) / 2.5, 0, 1)
L *= fade; R *= fade
st = np.stack([L, R], 1)[:int(DUR * SR)]
st = st / np.max(np.abs(st)) * 0.8
w = wave.open(sys.argv[1], 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((st * 32767).astype(np.int16).tobytes()); w.close()
