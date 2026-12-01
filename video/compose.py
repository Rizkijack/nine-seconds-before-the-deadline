import os, shutil, subprocess
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
PRESS = os.path.join(HERE, '..', 'press')
CARD = os.path.join(PRESS, 'makefun-card-9x16.mp4')
CARD_F = os.path.join(HERE, 'cardf')
ALL = os.path.join(HERE, 'all')
CODE = '37kydg3g'
FPS = 30

os.makedirs(CARD_F, exist_ok=True)
os.makedirs(ALL, exist_ok=True)
for p in (CARD_F, ALL):
    for f in os.listdir(p):
        os.remove(os.path.join(p, f))

subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', CARD, '-vf', 'fps=30',
                os.path.join(CARD_F, '%03d.png')], check=True)
card = sorted(os.listdir(CARD_F))
print('card frames', len(card))

# hold the last card frame for 3 more seconds
last = Image.open(os.path.join(CARD_F, card[-1])).convert('RGB')
n_hold = 90
for i in range(n_hold):
    last.save(os.path.join(CARD_F, '%03d.png' % (len(card) + i + 1)), compress_level=1)

card = sorted(os.listdir(CARD_F))
font = ImageFont.truetype('C:/Windows/Fonts/consolab.ttf', 62)
bb = font.getbbox(CODE)
ox, oy = 222 - bb[0], 1271 - (bb[1] + bb[3]) // 2
TYPE_START, PER = 46, 3
total = len(card)

base = sorted(os.listdir(os.path.join(HERE, 'frames')))
for i, name in enumerate(base, start=1):
    shutil.copyfile(os.path.join(HERE, 'frames', name), os.path.join(ALL, '%04d.png' % i))
print('base frames', len(base))

for i, name in enumerate(card, start=1):
    im = Image.open(os.path.join(CARD_F, name)).convert('RGB')
    d = ImageDraw.Draw(im)
    typed = ''
    if i >= TYPE_START:
        typed = CODE[:min(len(CODE), 1 + (i - TYPE_START) // PER)]
        d.rectangle([208, 1230, 217, 1312], fill=(255, 255, 255))
    done = i >= TYPE_START + PER * len(CODE)
    if typed:
        d.text((ox, oy), typed, font=font, fill=(25, 20, 25))
    if done:
        w = font.getbbox(typed)[2]
        if (i // 15) % 2 == 0:
            d.rectangle([ox + w + 5, 1234, ox + w + 11, 1308], fill=(25, 20, 25))
    im.save(os.path.join(ALL, '%04d.png' % (len(base) + i)), compress_level=1)
print('card frames', total, 'total', len(base) + total)
