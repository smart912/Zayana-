"""Soundtrack for the 'how I built Zayana's office' video: a light hijaz groove, pops, typing, clicks and chimes.
Usage: python3 make_office_audio.py out.wav TOTAL_SECONDS B_START"""
import numpy as np, wave, sys

SR = 44100
OUT, DUR, B = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
out = np.zeros(int(SR * DUR))
rng = np.random.default_rng(11)

def add(sig, t, gain=1.0):
    i = int(t * SR)
    if i >= len(out) or i < 0: return
    j = min(len(out), i + len(sig)); out[i:j] += sig[: j - i] * gain
def env(n, a=0.004, d=0.2):
    t = np.arange(n) / SR; return np.minimum(1, t / a) * np.exp(-t / d)
def tone(f, dur, d=0.25):
    n = int(dur * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * np.cumsum(np.broadcast_to(f, n)) / SR) * env(n, 0.004, d)
def noise(dur, d):
    n = int(dur * SR); x = rng.normal(0, 1, n); return np.convolve(x, np.ones(4) / 4, 'same') * env(n, .001, d)

# groove: 100 bpm, doum on 1 and the 'and' of 2, tek on 2, 3, 4
beat = 60 / 100
t = 0.0
while t < DUR - 1.2:
    for k, kind in ((0, 'doum'), (1, 'tek'), (1.5, 'doum'), (2, 'tek'), (3, 'tek'), (3.5, 'tek')):
        tt = t + k * beat
        if kind == 'doum': add(tone(np.linspace(110, 60, int(.3 * SR)), .3, .12), tt, .45)
        else: add(noise(.08, .018), tt, .16); add(tone(900, .06, .02), tt, .05)
    t += 4 * beat

# plucked hijaz line (D Eb F# G A Bb C), two notes per bar
scale = [293.7, 311.1, 370.0, 392.0, 440.0, 466.2, 523.3, 587.3]
motif = [0, 2, 3, 4, 3, 2, 1, 0, 4, 5, 4, 3, 2, 3, 1, 0]
def pluck(f, dur=.6):
    n = int(dur * SR); tt = np.arange(n) / SR
    s = sum(np.sin(2 * np.pi * f * h * tt) / h ** 1.6 for h in (1, 2, 3, 4))
    return s * env(n, .003, .22)
t, i = 0.0, 0
while t < DUR - 1.5:
    add(pluck(scale[motif[i % len(motif)]]), t, .13); t += 2 * beat; i += 1

def pop(tt, g=.32): add(tone(np.linspace(520, 980, int(.09 * SR)), .09, .05), tt, g)
def click(tt): add(noise(.03, .006), tt, .5)
def chime(tt):
    for k, f in enumerate((784, 988, 1175, 1568)): add(tone(f, 1.2, .5), tt + k * .07, .16)
def whoosh(tt, dur=.5):
    n = int(dur * SR); x = np.convolve(rng.normal(0, 1, n), np.ones(30) / 30, 'same')
    add(x * np.sin(np.pi * np.arange(n) / n) * .5, tt)

# part A (chat steps)
add(tone(np.linspace(160, 70, int(.35 * SR)), .35, .12), .15, .6)
for tt in (.75, 1.6, 2.4, 6.3, 6.9, 8.3, 11.7, 12.7, 13.0, 13.4, 13.8, 14.2, 14.7, 16.3, 17.1,
           18.0, 18.5, 19.0, 19.5, 20.3):
    pop(tt)
for tt in (3.6, 10.1, 15.9): whoosh(tt, .45)
whoosh(12.3, .4)
for a, z in ((4.0, 6.3), (10.5, 11.7), (16.3, 16.9)):
    for tt in np.arange(a, z, .085): click(tt + rng.uniform(0, .02))

# part B (screen recording): clicks on Maitha, the task chip, the send button; delivery chime
whoosh(B - .2, .45)
for tt in (2.1, 3.45, 5.45): click(B + tt); click(B + tt + .01)
chime(B + 12.1)

# end card
C = DUR - 3.8
whoosh(C - .1, .5); chime(C + .4)

fade = np.minimum(1, (DUR - np.arange(len(out)) / SR) / 1.2)
out *= np.clip(fade, 0, 1)
out /= max(1e-9, np.abs(out).max()) / .85
with wave.open(OUT, 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((out * 32767).astype(np.int16).tobytes())
