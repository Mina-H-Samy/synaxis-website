"""Tileable parchment layers, meant to be multiplied over a base colour in CSS.
Three tiles with unrelated sizes, so the combined pattern never visibly repeats.

    python3 _tools/parchment.py <folder to write into>      (needs numpy and Pillow)

It writes parch_grain.jpg, parch_mottle.jpg and parch_clouds.jpg, which the site serves as
img/parchment-grain.jpg, img/parchment-mottle.jpg and img/parchment-clouds.jpg, and a _preview.jpg."""
import sys, os
import numpy as np
from PIL import Image, ImageFilter
out = sys.argv[1]

def spectral(n, beta, seed, lo=0.0):
    """Tileable noise with a 1/f^beta power spectrum (random phases, inverse FFT)."""
    rng = np.random.default_rng(seed)
    fx = np.fft.fftfreq(n)[:, None]; fy = np.fft.fftfreq(n)[None, :]
    f = np.sqrt(fx * fx + fy * fy); f[0, 0] = 1.0
    amp = f ** (-beta / 2.0); amp[0, 0] = 0.0
    if lo: amp[f < lo] = 0.0
    x = np.fft.ifft2(amp * np.exp(1j * rng.uniform(0, 2 * np.pi, (n, n)))).real
    return (x - x.mean()) / x.std()

def smooth(x, a, b):
    t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)

def lerp(c0, c1, t):
    return np.asarray(c0)[None, None, :] * (1 - t[..., None]) + np.asarray(c1)[None, None, :] * t[..., None]

def save(rgb, name, q=82):
    Image.fromarray(np.clip(rgb * 255, 0, 255).astype(np.uint8)).save(os.path.join(out, name), quality=q)

WHITE = (1.0, 1.0, 1.0)

# 1. Broad clouding: slow drift between paler and tanner skin.
n = 512
c = spectral(n, 3.4, 11)
t = np.clip(0.55 + 0.27 * c, 0, 1)
a = lerp((0.945, 0.905, 0.815), WHITE, t)
save(a, "parch_clouds.jpg", 80)

# 2. Mottling, a few tide-line stains and foxing spots.
n = 768
m = spectral(n, 2.5, 23)
t = np.clip(0.62 + 0.22 * m, 0, 1)
b = lerp((0.962, 0.932, 0.862), WHITE, t)
s = spectral(n, 3.0, 31)
stain = smooth(s, 0.9, 2.6) * 0.42
b *= lerp(WHITE, (0.90, 0.82, 0.67), np.clip(stain, 0, 1))
rng = np.random.default_rng(5)
yy, xx = np.mgrid[0:n, 0:n]
fox = np.zeros((n, n))
for _ in range(26):
    cx, cy = rng.uniform(0, n, 2); r = rng.uniform(0.9, 3.6) ** 1.25; k = rng.uniform(0.06, 0.22)
    dx = np.minimum(np.abs(xx - cx), n - np.abs(xx - cx)); dy = np.minimum(np.abs(yy - cy), n - np.abs(yy - cy))
    fox = np.maximum(fox, k * np.exp(-(dx * dx + dy * dy) / (2 * r * r)))
b *= lerp(WHITE, (0.62, 0.47, 0.30), fox)
save(b, "parch_mottle.jpg", 82)

# 3. Grain: fine tooth of the skin, plus scattered follicle pores.
n = 800
g = 0.75 * spectral(n, 0.9, 41, lo=0.02) + 0.5 * spectral(n, 1.8, 43, lo=0.008)
g = (g - g.mean()) / g.std()
pores = spectral(n, 0.2, 47, lo=0.10)
pore = smooth(pores, 2.25, 3.0) * smooth(spectral(n, 2.6, 49), -0.2, 0.9)   # pores gather in patches
v = 0.965 + 0.024 * np.clip(g, -3, 3) - 0.10 * pore
gr = np.stack([v, v * 0.995, v * 0.975], -1)
save(gr, "parch_grain.jpg", 78)

# preview: how the three look multiplied over the base, at CSS scale (1 CSS px = 1 px here)
W, H = 1400, 900
def tile(name, css):
    im = Image.open(os.path.join(out, name)).resize((css, css), Image.LANCZOS)
    arr = np.asarray(im).astype(float) / 255
    reps = (H // css + 1, W // css + 1, 1)
    return np.tile(arr, reps)[:H, :W]
base = np.ones((H, W, 3)) * (np.array([0xf8, 0xf0, 0xdf]) / 255)
comp = base * tile("parch_clouds.jpg", 1500) * tile("parch_mottle.jpg", 1130) * tile("parch_grain.jpg", 400)
save(comp, "_preview.jpg", 90)
print("mean colour #%02x%02x%02x" % tuple(int(x) for x in comp.reshape(-1, 3).mean(0) * 255),
      "| lum range %.3f..%.3f" % (comp.mean(-1).min(), comp.mean(-1).max()),
      "| sizes:", {f: os.path.getsize(os.path.join(out, f)) // 1024 for f in ("parch_clouds.jpg", "parch_mottle.jpg", "parch_grain.jpg")})
