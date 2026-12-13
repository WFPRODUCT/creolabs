# Builds the creatives portfolio for the site. Originals stay untouched.
#   -lg  whole creative, long side up to 1600 px (lightbox, sitemap images)
#   ''   400x500 and -md 240x300: 4:5 tile cut from the top (portfolio grid, phone feed)
#   -sm  96x96 square from the top (hero capsule, avatar stacks)
# Usage: python scripts/creo-works.py "<folder with originals>"
import sys, os
from PIL import Image
src = sys.argv[1]
# index in the sorted folder listing -> (slug, name); order here is the order on the site
W = [
 (3, 'advokat', 'Адвокат'), (8, 'stazhirovki', 'Стажировки'),
 (4, 'aestel', 'День красоты'), (34, 'pyatyy-potok', 'Пятый поток'),
 (19, 'permanent', 'Перманент'), (25, 'angliyskiy', 'Английский'),
 (35, 'merch', 'Мерч'), (7, 'masshtab', 'Рост бизнеса'),
 (1, 'vyhodnye', 'Выходные'), (12, 'vizazhist', 'Визажист'),
 (2, 'chernyy-trafik', 'Чёрный'), (28, 'smas', 'SMAS-лифтинг'),
 (9, 'tov-dnk', 'ДНК бренда'), (32, 'manka', 'Манка'),
 (24, 'lazernaya-epilyatsiya', 'Эпиляция'), (18, 'haos-marketing', 'Маркетинг'),
 (6, 'stipendiya', 'Стипендия'), (11, 'november', 'November'),
 (16, 'top-3-perehody', 'Топ-3'), (37, 'operator-chata', 'Оператор'),
 (5, 'vozrast-40', 'Уход 40+'), (21, 'design-experience', 'Design UX'),
 (13, 'dogovor-arendy', 'Аренда'), (31, 'reels', 'Reels'),
 (10, 'microneedling', 'Микронидлинг'), (33, 'verni-sotku', 'Верни сотку'),
 (14, 'kachestvennyy-trafik', 'Трафик'), (20, 'serial-kontent', 'Контент'),
 (27, 'skidki', 'Скидки'), (22, 'slozhno-ne-dolgo', 'Стратегия'),
 (36, 'dizayner-ne-obyazan', 'Курс дизайна'), (17, 'solntse', 'Солнце'),
 (23, 'shveya', 'Швея'), (29, 'ultraformer', 'Ultraformer'),
 (15, 'vau-shrifty', 'Вау-шрифты'), (26, 'vopros-otvet', 'Вопросы'),
 (38, 'zabota', 'Салон красоты'), (39, 'sofya-chugunova', 'Эксперт'),
 (0, 'trafik-bez-slivov', 'Без сливов'), (30, 'formula-uspekha', 'Формула'),
]
files = sorted(os.listdir(src))
out = 'public/works'
for f in os.listdir(out): os.remove(os.path.join(out, f))
for i, slug, name in W:
  im = Image.open(os.path.join(src, files[i])).convert('RGB')
  w, h = im.size
  lg = im.copy(); lg.thumbnail((1600, 1600), Image.LANCZOS)
  lg.save(f'{out}/{slug}-lg.webp', 'WEBP', quality=82, method=6)
  th = min(h, round(w * 5 / 4)); tw = round(th * 4 / 5)
  tile = im.crop(((w - tw) // 2, 0, (w - tw) // 2 + tw, th))
  for suf, size in (('', (400, 500)), ('-md', (240, 300))):
    tile.resize(size, Image.LANCZOS).save(f'{out}/{slug}{suf}.webp', 'WEBP', quality=80, method=6)
  im.crop((0, 0, w, w)).resize((96, 96), Image.LANCZOS).save(f'{out}/{slug}-sm.webp', 'WEBP', quality=80, method=6)
print(len(W), 'works')
for i, slug, name in W: print(f"    {{ file: '{slug}', name: '{name}' }},")
