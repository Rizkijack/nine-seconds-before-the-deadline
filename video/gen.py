import math, os, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
BASE_T = 23.0
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'frames')
os.makedirs(OUT, exist_ok=True)

F = 'C:/Windows/Fonts/'
def fnt(name, size):
    return ImageFont.truetype(F + name, size)

MONO = lambda s: fnt('consolab.ttf', s)
HEAD = lambda s: fnt('arialbd.ttf', s)
COND = lambda s: fnt('bahnschrift.ttf', s)

BG_TOP = (10, 10, 15)
BG_BOT = (22, 14, 26)
TXT = (245, 245, 248)
DIM = (138, 138, 160)
DIM2 = (92, 92, 112)
AMBER = (255, 176, 32)
TEAL = (53, 224, 208)
RED = (255, 77, 94)

def ease(x):
    x = max(0.0, min(1.0, x))
    return 1 - (1 - x) ** 3

def lerp(a, b, k):
    return a + (b - a) * k

def mix(c1, c2, k):
    k = max(0.0, min(1.0, k))
    return tuple(int(lerp(c1[i], c2[i], k)) for i in range(3))

# ---------- background ----------
def make_bg():
    im = Image.new('RGB', (W, H), BG_TOP)
    d = ImageDraw.Draw(im)
    for y in range(H):
        d.line([(0, y), (W, y)], fill=mix(BG_TOP, BG_BOT, y / H))
    glow = Image.new('RGB', (W, H), (0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.ellipse([-350, -520, 950, 780], fill=(40, 22, 58))
    glow = glow.filter(ImageFilter.GaussianBlur(190))
    im = Image.blend(im, Image.blend(im, glow, 0.55), 0.85)
    d = ImageDraw.Draw(im)
    for x in range(0, W, 90):
        d.line([(x, 0), (x, H)], fill=(255, 255, 255))
    grid = Image.new('L', (W, H), 0)
    gd = ImageDraw.Draw(grid)
    for x in range(0, W, 90):
        gd.line([(x, 0), (x, H)], fill=9)
    for y in range(0, H, 90):
        gd.line([(0, y), (W, y)], fill=9)
    overlay = Image.new('RGB', (W, H), (255, 255, 255))
    im = Image.composite(overlay, im, grid)
    # vignette
    vig = Image.new('L', (W, H), 0)
    vd = ImageDraw.Draw(vig)
    vd.rectangle([0, 0, W, H], fill=255)
    vd.ellipse([-260, -160, W + 260, H + 160], fill=0)
    vig = vig.filter(ImageFilter.GaussianBlur(220))
    dark = Image.new('RGB', (W, H), (0, 0, 0))
    im = Image.composite(dark, im, vig)
    return im

BG = make_bg()

# ---------- leaderboard data ----------
random.seed(7)
NAMES = [
    'ghost-lantern', 'pixel-ferry', 'night-shift', 'copper-wren',
    'salt-marsh', 'tiny-compiler', 'red-eclipse', 'paper-kite', 'quiet-drift',
    'blue-courier', 'atom-split', 'harbour-light', 'north-star', 'moss-gate',
    'velvet-rail', 'iron-sparrow', 'amber-static', 'low-tide', 'date-line',
    'cobalt-fox', 'glass-harbour', 'slow-arrow', 'wheat-field', 'third-copy',
    'echo-chamber', 'dust-bowl', 'silver-fern', 'open-letter', 'hard-candy',
    'last-mile', 'bright-signal', 'paper-trail', 'broken-clock', 'final-draft',
]

# appear times inside the ten seconds: t 3.0 .. 12.3
entries = []
for i, nm in enumerate(NAMES):
    ap = 3.0 + (i / (len(NAMES) - 1)) * 8.6 + random.uniform(-0.35, 0.35)
    final = random.uniform(18, 92)
    entries.append({'name': nm, 'ap': ap, 'final': final, 'y': None, 'rank_prev': None})

# the buzzer entry: last one, strong
entries.append({'name': 'team-orbit', 'ap': 12.30, 'final': 84.6, 'y': None, 'rank_prev': None, 'ramp': 0.45})
entries.sort(key=lambda e: e['ap'])
for e in entries:
    e.setdefault('ramp', 2.2)

# control the closing order: two entries finish above the buzzer entry
others = sorted([e for e in entries if e['name'] != 'team-orbit'], key=lambda e: -e['final'])
others[0]['final'] = 93.8
others[1]['final'] = 88.1
for e in entries:
    if e['name'] != 'team-orbit' and e is not others[0] and e is not others[1]:
        e['final'] = min(e['final'], 82.0)

T_CLOSE = 13.0

def score_at(e, t):
    if t < e['ap']:
        return None
    p = min(1.0, (t - e['ap']) / e['ramp'])
    return e['final'] * (0.55 + 0.45 * ease(p)) + 0.6 * math.sin(t * 3.1 + e['ap'])

ROWS_TOP = 620
ROW_H = 112
VIS = 9

# ---------- helpers ----------
def rrect(d, box, r, fill=None, outline=None, width=2):
    d.rounded_rectangle(box, radius=r, fill=fill, outline=outline, width=width)

def text(d, xy, s, font, fill, anchor='la'):
    d.text(xy, s, font=font, fill=fill, anchor=anchor)

def money(x):
    return '$%.2f' % x

# ---------- scenes ----------
def scene_hook(d, t):
    # 0.0 - 3.0
    k = ease(t / 0.7)
    a = int(255 * k)
    text(d, (W // 2, 640), 'THE LAST', HEAD(88), (a, a, a), 'ma')
    text(d, (W // 2, 760), 'TEN SECONDS', HEAD(112), (255, 176, 32, a) if False else mix(BG_TOP, AMBER, k), 'ma')
    text(d, (W // 2, 980), '1,204 entries  ·  50 paid places  ·  $100', MONO(34), mix(BG_TOP, DIM, k), 'ma')
    # thin rule
    d.line([(W // 2 - 260, 1060), (W // 2 + 260, 1060)], fill=mix(BG_TOP, (70, 70, 90), k), width=3)
    clock = 10.0
    text(d, (W // 2, 1150), '00:00:%04.1f' % clock, MONO(112), mix(BG_TOP, TXT, k), 'ma')
    text(d, (W // 2, 1300), 'until the board locks', MONO(32), mix(BG_TOP, DIM2, k), 'ma')

def draw_clock(d, t, big=True):
    rem = max(0.0, T_CLOSE - t)
    s = '00:00:%04.1f' % rem
    col = TXT
    if rem < 3.0:
        col = mix(AMBER, RED, 0.5 + 0.5 * math.sin(t * 9))
    if big:
        text(d, (W // 2, 330), s, MONO(126), col, 'mm')
    text(d, (W // 2, 410), 'TIME LEFT', MONO(26), DIM2, 'ma')

def scene_board(d, t, dim=1.0, show_clock=True):
    # visible rows by rank
    live = [(e, score_at(e, t)) for e in entries]
    live = [(e, s) for e, s in live if s is not None]
    live.sort(key=lambda p: -p[1])
    if show_clock:
        draw_clock(d, t)
        # header
        text(d, (56, 200), 'LIVE BOARD', MONO(30), DIM)
        n = 1152 + int(min(52, 52 * ease((t - 3.0) / 8.0)))
        text(d, (1024, 200), 'ENTRIES %s' % format(n, ','), MONO(30), DIM, 'ra')
    # rows
    shown = live[:VIS]
    for idx, (e, s) in enumerate(shown):
        target_y = ROWS_TOP + idx * ROW_H
        if e['y'] is None:
            e['y'] = target_y + 70
        e['y'] = lerp(e['y'], target_y, 0.28)
        y = e['y']
        if y > ROWS_TOP + VIS * ROW_H + 60:
            continue
        appear = min(1.0, (t - e['ap']) / 0.35)
        hot = appear < 0.55
        base = mix((20, 20, 28), (34, 26, 44), 0.5)
        if hot:
            base = mix(base, (60, 40, 24), 1 - appear / 0.55)
        rrect(d, [56, y + 6, 1024, y + ROW_H - 10], 20, fill=base)
        # rank
        rk = idx + 1
        rcol = AMBER if rk == 1 else (TEAL if rk <= 3 else DIM)
        text(d, (100, y + ROW_H // 2 - 12), str(rk), MONO(44), rcol, 'ma')
        text(d, (170, y + 28), e['name'], HEAD(38), TXT)
        # bar
        bw = 420
        prog = max(0.0, min(1.0, s / 100.0))
        d.rounded_rectangle([170, y + 76, 170 + bw, y + 84], radius=4, fill=(48, 48, 64))
        d.rounded_rectangle([170, y + 76, 170 + max(6, bw * prog), y + 84], radius=4,
                            fill=mix(TEAL, AMBER, prog))
        text(d, (990, y + ROW_H // 2 - 12), '%.1f' % s, MONO(46), TXT, 'ma')

def scene_final(d, t):
    # 12.30 - 13.0 : the buzzer entry takes rank 3
    p = ease((t - 12.30) / 0.45)
    ph = int(360 * p)
    y0 = 760
    rrect(d, [70, y0, 1010, y0 + ph], 28, fill=(24, 18, 30), outline=mix(BG_TOP, AMBER, p), width=4)
    a = int(255 * p)
    text(d, (540, y0 + 60), 'ENTRY #1204', MONO(58), mix(BG_TOP, AMBER, p), 'ma')
    text(d, (540, y0 + 150), 'posted 00:00:00.7', MONO(46), mix(BG_TOP, TXT, p), 'ma')
    text(d, (540, y0 + 240), 'team-orbit  →  rank 3', HEAD(50), mix(BG_TOP, TEAL, p), 'ma')

def scene_lock(d, t):
    # 13.0 - 16.5
    scene_board(d, t, show_clock=False)
    # dim the board
    ov = Image.new('RGBA', (W, H), (8, 8, 12, 150))
    return ov

def draw_lock_overlay(d, t):
    k = ease((t - 13.0) / 0.4)
    text(d, (W // 2, 330), '00:00:00.0', MONO(126), mix(BG_TOP, RED, k), 'mm')
    text(d, (W // 2, 410), 'CLOSED', MONO(26), mix(BG_TOP, DIM2, k), 'ma')
    s = 'LOCKED'
    sc = 1.0 + 0.14 * (1 - ease((t - 13.0) / 0.35))
    f = MONO(int(84 * sc))
    text(d, (W // 2, 1740), s, f, mix(BG_TOP, AMBER, k), 'ma')

def scene_payout(d, t):
    # 16.5 - 20.5
    k = ease((t - 16.5) / 0.5)
    text(d, (W // 2, 600), 'TOP 50 SPLIT $100', HEAD(76), mix(BG_TOP, TXT, k), 'ma')
    rows = [('1st', '$20', AMBER), ('2nd', '$11', TXT), ('3rd', '$7', TEAL), ('51st', '$0', RED)]
    y = 820
    for i, (pl, am, col) in enumerate(rows):
        kk = ease((t - 16.6 - i * 0.18) / 0.4)
        if kk <= 0:
            continue
        yy = y + i * 160 + (1 - kk) * 40
        a = mix(BG_TOP, col, kk)
        text(d, (300, yy), pl, MONO(64), a, 'la')
        text(d, (760, yy), am, MONO(64), a, 'ra')
        d.line([(300, yy + 110), (760, yy + 110)], fill=mix(BG_TOP, (60, 60, 80), kk), width=3)
    kk = ease((t - 17.4) / 0.5)
    text(d, (W // 2, 1600), 'place 51 gets nothing', MONO(34), mix(BG_TOP, DIM, kk), 'ma')

def scene_next(d, t):
    # 20.5 - 23.0
    k = ease((t - 20.5) / 0.5)
    text(d, (W // 2, 900), 'THE NEXT BOARD', HEAD(54), mix(BG_TOP, DIM, k), 'ma')
    text(d, (W // 2, 990), 'IS ALREADY OPEN', HEAD(88), mix(BG_TOP, TXT, k), 'ma')
    kk = ease((t - 21.0) / 0.5)
    text(d, (W // 2, 1140), 'same rules · new clock', MONO(36), mix(BG_TOP, AMBER, kk), 'ma')
    k2 = ease((t - 21.5) / 0.4)
    text(d, (W // 2, 1700), 'make.fun', HEAD(64), mix(BG_TOP, TXT, k2), 'ma')

def render(t):
    im = BG.copy()
    d = ImageDraw.Draw(im)
    if t < 3.0:
        scene_hook(d, t)
    elif t < 12.30:
        scene_board(d, t)
    elif t < 13.0:
        scene_board(d, t, show_clock=False)
        dark = Image.new('RGB', (W, H), (8, 8, 12))
        im = Image.blend(im, dark, 0.5)
        d = ImageDraw.Draw(im)
        draw_clock(d, t)
        scene_final(d, t)
    elif t < 16.5:
        scene_board(d, t, show_clock=False)
        dark = Image.new('RGB', (W, H), (8, 8, 12))
        im = Image.blend(im, dark, 0.55)
        d = ImageDraw.Draw(im)
        draw_lock_overlay(d, t)
    elif t < 20.5:
        scene_payout(d, t)
    else:
        scene_next(d, t)
    return im

if __name__ == '__main__':
    n = int(BASE_T * FPS)
    for i in range(n):
        t = i / FPS
        render(t).save(os.path.join(OUT, '%04d.png' % i), compress_level=1)
        if i % 100 == 0:
            print('frame', i, '/', n, flush=True)
    print('done', n)
