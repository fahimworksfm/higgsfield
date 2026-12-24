#!/usr/bin/env python3
"""Ride Now: film-like outdoor sound. numpy + ffmpeg only, same sound every run. Arrays are (samples, 2) float at 48 kHz.

    beds   : treat_bed(x)                       dark, calm, narrower, further away
    effects: deharsh(y, keep)                   only outside keep = protect(n, windows); inside it the samples are untouched
             weight(y, keep), thumps(y, a, b)   low end; hoof hits in a window
             space(y, keep, "canyon", -20)      the reverb send (returns only the reverb: add it)
             air_low(n, "canyon")               a quiet low rumble to lay under a scene
             calm(y, keep)                      holds the few loudest hits before the bus
    room   : make_room(under, y, lines)         beds, lows and reverb give way slowly under a quiet line
    mix    : final_bus(mix, lufs=-16, tp=-1.5)  gain and a slow, clean limiter. Use it INSTEAD of final.sh's volume/alimiter.
"""
import re, subprocess
import numpy as np

SR = 48000
S = lambda t: int(round(t * SR))
amp = lambda d: 10 ** (np.asarray(d) / 20)
db = lambda x: 20 * np.log10(np.sqrt(np.mean(np.square(x, dtype=np.float64))) + 1e-9)


# ---------- tools
def eq(x, points):
    """Smooth EQ without phase shift. points: [(Hz, dB), ...], straight lines on a log frequency axis."""
    n = len(x); pad = S(0.1); m = 1
    while m < n + 2 * pad: m *= 2
    f = np.maximum(np.fft.rfftfreq(m, 1 / SR), 1)
    p = np.array(points, float)
    g = amp(np.interp(np.log2(f), np.log2(p[:, 0]), p[:, 1])).astype(np.float32)
    out = np.empty((n, x.shape[1]), np.float32)
    for c in range(x.shape[1]):
        out[:, c] = np.fft.irfft(np.fft.rfft(np.pad(x[:, c], (pad, m - n - pad))) * g, m)[pad:pad + n]
    return out


LOWPASS = lambda f: [(20, 0), (f / 2, 0), (f, -3), (f * 2, -12), (f * 4, -28)]


def thirds(x):
    c = 50 * 2 ** (np.arange(0, 26) / 3)
    n = 8192; m = x if x.ndim == 1 else None
    P = 0
    for y in ([m] if m is not None else x.T):
        k = len(y) // n
        P = P + np.median(np.abs(np.fft.rfft(y[:k * n].reshape(k, n) * np.hanning(n), axis=1)) ** 2, 0)
    f = np.fft.rfftfreq(n, 1 / SR)
    return c, np.array([10 * np.log10(P[(f >= a / 1.1225) & (f < max(a * 1.1225, a / 1.1225 + 6))].sum() + 1e-14) for a in c])


def _frames(x, n, hop):
    w = np.sqrt(np.hanning(n + 1)[:n]).astype(np.float32)
    y = np.pad(x, (n, n + hop))
    return np.fft.rfft(np.lib.stride_tricks.sliding_window_view(y, n)[::hop] * w, axis=1).astype(np.complex64), w


def _back(F, w, n, hop, ln):
    f = np.fft.irfft(F, n, axis=1).astype(np.float32) * w
    out = np.zeros((len(f) - 1) * hop + n, np.float32)
    r = n // hop
    for i in range(r):   # frames i, i+r, ... don't overlap
        g = f[i::r].reshape(-1); out[i * hop:i * hop + len(g)] += g
    return out[n:n + ln] / (r / 2)


def _medtrack(L, win, step):
    k = win // 2; P = np.pad(L, ((k, k), (0, 0)), "edge")
    at = np.arange(0, len(L), step)
    m = np.array([np.median(P[i:i + win:4], 0) for i in at])
    return np.stack([np.interp(np.arange(len(L)), at, m[:, j]) for j in range(L.shape[1])], 1)


def tame(x, over=5.0, ratio=4.0, lo=1200, win=1.2):
    """Soften ticks, crackles, drops and chirps: each half-octave above lo may rise only `over` dB above its own running level;
    what goes beyond is divided by ratio. 2.7 ms steps, looks ahead, both channels move together."""
    n, hop = 512, 128
    F0, w = _frames(x[:, 0], n, hop); F1, _ = _frames(x[:, 1], n, hop)
    f = np.fft.rfftfreq(n, 1 / SR)
    c = lo * 2 ** np.arange(0, np.log2(20000 / lo) + .01, .5)
    P = np.abs(F0) ** 2 + np.abs(F1) ** 2
    L = np.stack([10 * np.log10(P[:, (f >= a / 1.19) & (f < a * 1.19)].sum(1) + 1e-13) for a in c], 1)
    cut = np.maximum(0, L - _medtrack(L, int(win * SR / hop), 24) - over) * (1 - 1 / ratio)
    cut = np.maximum.reduce([cut, np.roll(cut, -1, 0), np.roll(cut, 1, 0) * .8, np.roll(cut, 2, 0) * .5])
    g = np.stack([np.interp(np.log2(np.maximum(f, 1)), np.log2(np.r_[lo / 1.6, c]), np.r_[0, r]) for r in cut.astype(np.float32)])
    g = amp(-g).astype(np.float32)
    return np.stack([_back(F0 * g, w, n, hop, len(x)), _back(F1 * g, w, n, hop, len(x))], 1)


def width(x, side=-6.0, mono_below=150):
    """Sides no louder than `side` dB against the middle (0 = two unrelated ears, which feels inside the head); mono lows."""
    m, s = x.mean(1), (x[:, 0] - x[:, 1]) / 2
    s = s * amp(min(0, side - (db(s) - db(m))))
    s = eq(s[:, None], [(20, -40), (mono_below / 2, -24), (mono_below, -6), (mono_below * 2, 0), (20000, 0)])[:, 0]
    return np.stack([m + s, m - s], 1).astype(np.float32)


# K-weighting and loudness (BS.1770)
def kweight(x):
    f = np.maximum(np.fft.rfftfreq(len(x), 1 / SR), 1e-3); z = np.exp(2j * np.pi * f / SR); H = 1
    for b, a in (((1.53512485958697, -2.69169618940638, 1.19839281085285), (1, -1.69065929318241, .73248077421585)),
                 ((1, -2, 1), (1, -1.99004745483398, .99007225036621))):
        H = H * (b[0] + b[1] / z + b[2] / z ** 2) / (a[0] + a[1] / z + a[2] / z ** 2)
    return np.fft.irfft(np.fft.rfft(x, axis=0) * H[:, None], len(x), axis=0)


def lufs(x):
    if len(x) < S(.4): x = np.pad(x, ((0, S(.4) - len(x)), (0, 0)))
    p = np.cumsum(np.r_[0, (kweight(x) ** 2).sum(1)]); h = S(.1); i = np.arange(0, len(x) - S(.4) + 1, h)
    e = (p[i + S(.4)] - p[i]) / S(.4); l = -.691 + 10 * np.log10(e + 1e-14)
    e = e[l > -70]
    if not len(e): return -120.0
    r = -.691 + 10 * np.log10(e.mean()) - 10
    return float(-.691 + 10 * np.log10(e[-.691 + 10 * np.log10(e) > r].mean()))


# ---------- 1. beds
def treat_bed(x, slope=-3.5, strength=.7, over=4.0, top=8000, side=-6.0, far=None):
    """A raw background into a film atmosphere: spikes softened, its tone tilted most of the way to `slope` dB/octave (third-octave
    bands; the show's own approved clips measure about -3.5), soft top, narrower, mono lows, a little open-air reverb (far, dB)."""
    y = tame(x, over)
    c, L = thirds(y)
    ref = L[(c > 250) & (c < 700)].mean()
    want = ref + slope * np.log2(c / 420)
    want[c < 160] = np.minimum(want[c < 160], ref + slope * np.log2(160 / 420) - (np.log2(160 / c[c < 160])) * 1.5)
    g = np.clip((want - L) * strength, -20, 9)
    g = np.convolve(np.pad(g, 2, "edge"), np.array([1, 2, 3, 2, 1]) / 9, "valid")
    y = eq(y, [(20, -12), (38, g[0] - 3)] + list(zip(c, g)) + [(20000, g[-1] - 3)])
    y = width(eq(y, LOWPASS(top)), side)
    return y if far is None else y + reverb(y, "open") * amp(far)


# ---------- 2. effects
def protect(n, windows, pad=.12, fade=.35):
    """1 where samples must stay as they are (the lines; "Allah re"), 0 where they may be treated, soft between."""
    k = np.zeros(n, np.float32); r = S(fade); up = (.5 - .5 * np.cos(np.linspace(0, np.pi, r))).astype(np.float32)
    for w in windows:
        a, b = max(0, S(w[0] - pad)), min(n, S(w[1] + pad))
        k[a:b] = 1
        q = min(r, a); k[a - q:a] = np.maximum(k[a - q:a], up[r - q:])
        q = min(r, n - b); k[b:b + q] = np.maximum(k[b:b + q], up[::-1][:q])
    return k


def deharsh(y, keep, target=-13.0, amount=.65, most=9.0, over=7.0):
    """Effects outside the lines: ticks softened, and where 2-10 kHz is higher than target dB against 80-500 Hz the top is turned
    down by amount x the excess (0.15 s moves). Dark sounds are left alone. Exactly the input where keep is 1."""
    z = tame(y, over, 3.0, 1800)
    n, hop = 2048, 512
    F0, w = _frames(z[:, 0], n, hop); F1, _ = _frames(z[:, 1], n, hop)
    f = np.fft.rfftfreq(n, 1 / SR); P = np.abs(F0) ** 2 + np.abs(F1) ** 2
    sm = lambda v: np.convolve(np.pad(v, 7, "edge"), np.hanning(17)[1:-1] / np.hanning(17).sum(), "valid")
    lo, hi = sm(P[:, (f > 80) & (f < 500)].sum(1)), sm(P[:, (f > 2000) & (f < 10000)].sum(1))
    cut = np.clip((10 * np.log10((hi + 1e-10) / (lo + 1e-10)) - target) * amount, 0, most)
    sh = np.interp(np.log2(np.maximum(f, 1)), np.log2([700, 2200, 6000, 20000]), [0, .75, 1, 1.25])
    g = amp(-cut[:, None] * sh[None]).astype(np.float32)
    z = np.stack([_back(F0 * g, w, n, hop, len(y)), _back(F1 * g, w, n, hop, len(y))], 1)
    k = keep[:, None]
    return np.where(k >= 1, y, y * k + z * (1 - k)).astype(np.float32)


# ---------- 3. space
IR = {  # delay s, dB of the far-wall returns; tail start, tail RT60, tail level, dullness (low-pass Hz)
    "canyon": ([(.085, -7), (.19, -9), (.31, -10), (.47, -13), (.66, -16), (.93, -21)], .07, 2.6, 0, 2600),
    "valley": ([(.23, -9), (.52, -14)], .12, 1.6, -4, 1900),
    "open": ([(.045, -10), (.11, -14)], .03, .7, -5, 2400)}


def reverb(x, kind="canyon", seed=1899):
    """100 % wet, rms close to the input's. Dark, no lows under 120 Hz, wider than the source."""
    taps, at, rt, lvl, lp = IR[kind]; n = S(at + rt); r = np.random.default_rng(seed)
    h = np.zeros((n, 2), np.float32); t = np.arange(n - S(at)) / SR
    tail = r.standard_normal((len(t), 2)) * (10 ** (-3 * t / rt) * np.minimum(1, t / .06))[:, None]
    h[S(at):] = tail / np.sqrt((tail ** 2).sum(0)) * amp(lvl)
    for i, (d, g) in enumerate(taps):   # a wall gives a smeared return, not a click: 25 ms of noise
        b = r.standard_normal((S(.025), 2)) * np.hanning(S(.025))[:, None]; b /= np.sqrt((b ** 2).sum(0))
        k = S(d); q = min(len(b), n - k); h[k:k + q] += b[:q] * amp(g) * ([1, .7] if i % 2 else [.7, 1])
    h = eq(h, [(20, -30), (70, -18), (130, -4), (220, 0), (lp / 1.5, 0), (lp, -3), (lp * 2, -14), (lp * 4, -32)])
    m = 1
    while m < len(x) + n: m *= 2
    mono = .7 * x + .3 * x[:, ::-1]
    return np.stack([np.fft.irfft(np.fft.rfft(mono[:, c], m) * np.fft.rfft(h[:, c], m), m)[:len(x)] for c in (0, 1)], 1).astype(np.float32)


def space(y, keep, kind="canyon", level=-18.0, windows=None):
    """The send: only what is outside the lines goes in; its tail may pass softly behind the next line. Add the result to y."""
    k = 1 - keep
    if windows is not None: k = k * protect(len(y), windows, 0, .4)
    return reverb(y * k[:, None], kind) * amp(level)


# ---------- 4. low end
def notch(y, windows, f, depth=-9.0, q=9.0):
    """One steady whine out, only inside the windows (0.25 s fades)."""
    b = f / q; z = eq(y, [(20, 0), (f - 1.5 * b, 0), (f - .4 * b, depth), (f + .4 * b, depth), (f + 1.5 * b, 0), (20000, 0)])
    k = protect(len(y), windows, 0, .25)[:, None]
    return (y * (1 - k) + z * k).astype(np.float32)


def weight(y, keep, gain=4.0, f=110):
    """More body under the effects (low shelf), not under the lines."""
    z = eq(y, [(20, -12), (32, 0), (45, gain), (f, gain), (f * 2.4, 0), (20000, 0)])
    k = keep[:, None]
    return np.where(k >= 1, y, y * k + z * (1 - k)).astype(np.float32)


def thumps(y, a, b, level=-7.0, f=62, gap=.085, ring=.11):
    """Hooves and falls between a and b (s): a soft low hit under each attack already in the sound. level: dB against the attack."""
    out = np.zeros_like(y); x = y[S(a):S(b)]
    h = eq(x, [(20, -40), (90, -6), (130, 0), (900, 0), (1800, -30), (20000, -60)]).mean(1)
    n = S(.005); e = np.sqrt((h[:len(h) // n * n].reshape(-1, n) ** 2).mean(1)); e = np.convolve(e, np.ones(3) / 3, "same")
    slow = np.convolve(e, np.ones(40) / 40, "same"); on = e / (slow + 1e-6)
    last, hits = -1e9, 0
    t = np.arange(S(ring * 4)) / SR
    hit = np.sin(2 * np.pi * (f * t + f * .5 * .03 * (1 - np.exp(-t / .03)))) * np.exp(-t / ring) * np.minimum(1, t / .004)
    hit[-S(.05):] *= np.linspace(1, 0, S(.05))
    for i in range(1, len(e) - 1):
        if on[i] > 1.35 and e[i] >= e[i - 1] and e[i] > e[i + 1] and (i - last) * .005 > gap:
            p = S(a) + i * n; q = min(len(hit), len(y) - p)
            out[p:p + q] += (hit[:q] * e[i] * 2 ** .5 * amp(level))[:, None]; last = i; hits += 1
    return out, hits


def air_low(n, kind="canyon", seed=7):
    """The low breath of a big place: slow moving noise. Bring to level with amp(level - db(x))."""
    lo, hi = {"canyon": (38, 150), "valley": (45, 190), "fire": (55, 230)}[kind]
    r = np.random.default_rng(seed); x = r.standard_normal((n, 2)).astype(np.float32); x = x.mean(1, keepdims=True) * 1.2 + x * .35
    x = eq(x, [(20, -36), (lo, 0), (hi, -5), (hi * 2, -20), (hi * 5, -44), (20000, -80)])
    k = np.arange(0, n + S(4), S(1.7 if kind != "fire" else .45)); g = np.interp(np.arange(n), k, r.uniform(-3.5, 2.5, len(k)))
    return (x * amp(g)[:, None]).astype(np.float32)


def make_room(under, voice, lines, want=13.0, most=6.0, ease=.9):
    """Everything laid under the voices steps back, only as far as a quiet line needs and slowly (0.9 s): no pumping."""
    ku, kv = kweight(under), kweight(voice); g = np.zeros(len(under) // 480 + 1)
    for s, e in lines:
        need = np.clip(want - (db(kv[S(s):S(e)]) - db(ku[S(s):S(e)])), 0, most)
        a, b, r = int(s * 100) - 10, int(e * 100) + 10, int(ease * 100)
        k = np.interp(np.arange(len(g)), [a - r, a, b, b + r], [0, need, need, 0]); g = np.maximum(g, k)
    g = np.convolve(np.pad(g, 15, "edge"), np.hanning(33)[1:-1] / np.hanning(33).sum(), "valid")
    return (under * amp(-np.interp(np.arange(len(under)), np.arange(len(g)) * 480, g))[:, None]).astype(np.float32)


def calm(y, keep, peak=-8.0):
    """The few loudest effect hits (the fall, the splash) held to `peak` dB before the bus, so the whole film need not come down."""
    k = keep[:, None]
    return np.where(k >= 1, y, y * k + limiter(y, peak, release=.25)[0] * (1 - k)).astype(np.float32)


# ---------- 5. the final bus
def _tp(x):
    """Peak per 1 ms with 4x oversampling, so between-sample peaks count."""
    n = 48; L = len(x) // n + 1; out = np.zeros(L); B = 9600
    for s in range(0, len(x), B):
        a, b = max(0, s - 480), min(len(x), s + B + 480); y = x[a:b]; m = len(y)
        F = np.fft.rfft(y, axis=0); u = np.abs(np.fft.irfft(F, 4 * m, axis=0) * 4).max(1)
        u = u[(s - a) * 4:(s - a + min(B, len(x) - s)) * 4]; u = np.pad(u, (0, -len(u) % (4 * n))).reshape(-1, 4 * n).max(1)
        out[s // n:s // n + len(u)] = u
    return out


def limiter(x, tp=-1.5, look=6, release=.35):
    """Clean peak limiter: 6 ms look-ahead, 350 ms release, no make-up gain, no drive. Returns sound and gain (dB, per ms)."""
    need = np.minimum(1, amp(tp - .15) / np.maximum(_tp(x), 1e-6))
    P = np.pad(need, look, constant_values=1); g = np.lib.stride_tricks.sliding_window_view(P, 2 * look + 1).min(1).copy()
    c = 1 - np.exp(-.001 / release)
    for i in range(1, len(g)): g[i] = min(g[i], g[i - 1] + (1 - g[i - 1]) * c)
    w = np.hanning(look + 2)[1:-1]; w /= w.sum()
    g = np.convolve(np.pad(g, (look // 2, look - look // 2 - 1), "edge"), w, "valid")
    G = np.interp(np.arange(len(x)), np.arange(len(g)) * 48 + 24, g)
    return (x * G[:, None]).astype(np.float32), 20 * np.log10(g)


def final_bus(x, target=-16.0, tp=-1.5, most_limit=5.0, hold=()):
    """To target LUFS with peaks under tp. The limiter never takes more than most_limit dB: the film then ends a little quieter,
    and the report says so. hold: windows the limiter must not shape ("Allah re"); if they would hit it, their level comes down
    evenly instead (0.6 s ramps outside the window), so the waveform keeps its shape."""
    def run(g):
        z = x * amp(g)
        for s, e in hold:
            a, b = S(s - .02), S(e + .02)
            over = max(0.0, float(20 * np.log10(_tp(z[a:b]).max() + 1e-9)) - (tp - .2))
            r = S(.6); z = z * amp(-over * np.interp(np.arange(len(z)), [a - r, a, b, b + r], [0, 1, 1, 0]))[:, None]
            held.append(over)
        y, r = limiter(z, tp)
        return y, r
    held = []; g = target - lufs(x)
    for _ in range(6):
        y, r = run(g); d = target - lufs(y); deep = -r.min() - most_limit
        if deep > .05: g -= deep; y, r = run(g); break
        if abs(d) < .1: break
        g += min(d, max(.05, -deep)) if deep > -.5 else d
    rep = dict(gain=round(float(g), 1), lufs=round(lufs(y), 1), most_limited=round(float(-r.min()), 1),
               limited_over_1dB=f"{np.mean(r < -1) * 100:.1f}% of the time", held_down=round(held[-1], 1) if held else 0)
    return y, rep


def check(path):
    e = subprocess.run(["ffmpeg", "-nostdin", "-threads", "2", "-i", path, "-vn", "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr.split("Summary:")[-1]
    return {k: float(re.search(p + r":\s+(-?[\d.]+)", e)[1]) for k, p in (("LUFS", "I"), ("LRA", "LRA"), ("true_peak", "Peak"))}
