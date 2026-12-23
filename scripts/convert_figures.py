import os
from PIL import Image

os.makedirs('Project_Report/figures', exist_ok=True)

files = [
  'C:/Users/Admin/.gemini/antigravity/brain/a298bc97-20a7-432e-bd23-70bd95ebf22c/.user_uploaded/media_1795104183672_8c359ac1.jpg',
  'C:/Users/Admin/.gemini/antigravity/brain/a298bc97-20a7-432e-bd23-70bd95ebf22c/.user_uploaded/media_1795162260289_ce9247cc.jpg',
  'C:/Users/Admin/.gemini/antigravity/brain/a298bc97-20a7-432e-bd23-70bd95ebf22c/.user_uploaded/media_1795162280241_d6282117.jpg',
  'C:/Users/Admin/.gemini/antigravity/brain/a298bc97-20a7-432e-bd23-70bd95ebf22c/.user_uploaded/media_1795162298235_f3676ac1.jpg',
  'C:/Users/Admin/.gemini/antigravity/brain/a298bc97-20a7-432e-bd23-70bd95ebf22c/.user_uploaded/media_1795162314837_17d7669e.jpg',
  'C:/Users/Admin/.gemini/antigravity/brain/a298bc97-20a7-432e-bd23-70bd95ebf22c/.user_uploaded/media_1795162374360_884067da.png',
  'C:/Users/Admin/.gemini/antigravity/brain/a298bc97-20a7-432e-bd23-70bd95ebf22c/.user_uploaded/media_1795162388437_de7638d0.jpg',
  'C:/Users/Admin/.gemini/antigravity/brain/a298bc97-20a7-432e-bd23-70bd95ebf22c/.user_uploaded/media_1795162398478_8591cfc7.png',
  'C:/Users/Admin/.gemini/antigravity/brain/a298bc97-20a7-432e-bd23-70bd95ebf22c/.user_uploaded/media_1795162448779_778c45f6.png',
  'C:/Users/Admin/.gemini/antigravity/brain/a298bc97-20a7-432e-bd23-70bd95ebf22c/.user_uploaded/media_1795162457015_027a6413.png',
  'C:/Users/Admin/.gemini/antigravity/brain/a298bc97-20a7-432e-bd23-70bd95ebf22c/.user_uploaded/media_1795162469893_18c38f51.jpg',
  'C:/Users/Admin/.gemini/antigravity/brain/a298bc97-20a7-432e-bd23-70bd95ebf22c/.user_uploaded/media_1795162478890_a874dc33.png',
  'C:/Users/Admin/.gemini/antigravity/brain/a298bc97-20a7-432e-bd23-70bd95ebf22c/.user_uploaded/media_1795162519757_62007b02.png'
]

for idx, src in enumerate(files, 1):
    dst = os.path.join('Project_Report', 'figures', f'fig_6_{idx}.png')
    im = Image.open(src)
    if im.mode in ('RGBA', 'LA') or (im.mode == 'P' and 'transparency' in im.info):
        im = im.convert('RGBA')
    else:
        im = im.convert('RGB')
    im.save(dst, 'PNG')
    print(f'Converted {os.path.basename(src)} -> {dst} ({im.size})')

print("All screenshots converted to clean PNGs in Project_Report/figures successfully.")

