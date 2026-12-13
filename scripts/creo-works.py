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
 (3, 'advokat', 'Адвокат по семейным делам'), (8, 'stazhirovki', 'Стажировки'),
 (4, 'aestel', 'День красоты в клинике'), (34, 'pyatyy-potok', 'Пятый поток'),
 (19, 'permanent', 'Мастер перманента'), (25, 'angliyskiy', 'Уроки английского'),
 (35, 'merch', 'Мерч'), (7, 'masshtab', 'Масштабирование бизнеса'),
 (1, 'vyhodnye', 'Выходные, которые меняют всё'), (12, 'vizazhist', 'Визажист'),
 (2, 'chernyy-trafik', 'Чёрный трафик'), (28, 'smas', 'SMAS-лифтинг'),
 (9, 'tov-dnk', 'TOV и ДНК бренда'), (32, 'manka', 'Манка'),
 (24, 'lazernaya-epilyatsiya', 'Лазерная эпиляция'), (18, 'haos-marketing', 'Хаос в маркетинге'),
 (6, 'stipendiya', 'Тайна стипендии'), (11, 'november', 'November'),
 (16, 'top-3-perehody', 'Топ-3 перехода'), (37, 'operator-chata', 'Оператор чата'),
 (5, 'vozrast-40', 'Уход 40+'), (21, 'design-experience', 'Design Experience'),
 (13, 'dogovor-arendy', 'Договор аренды'), (31, 'reels', 'Космический Reels'),
 (10, 'microneedling', 'Microneedling'), (33, 'verni-sotku', 'Верни сотку'),
 (14, 'kachestvennyy-trafik', 'Качественный трафик'), (20, 'serial-kontent', 'Сериальный контент'),
 (27, 'skidki', 'Приятные скидки'), (22, 'slozhno-ne-dolgo', 'Сложно не значит долго'),
 (36, 'dizayner-ne-obyazan', 'Дизайнер не обязан'), (17, 'solntse', 'Солнце и кожа'),
 (23, 'shveya', 'Вакансия швеи'), (29, 'ultraformer', 'Ultraformer'),
 (15, 'vau-shrifty', 'Вау-шрифты'), (26, 'vopros-otvet', 'Вопрос — ответ'),
 (38, 'zabota', 'Забота в салоне'), (39, 'sofya-chugunova', 'Софья Чугунова'),
 (0, 'trafik-bez-slivov', 'Трафик без сливов'), (30, 'formula-uspekha', 'Формула успеха'),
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
