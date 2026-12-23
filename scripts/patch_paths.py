import os
import re

mapping = {
    'media_1795104183672_8c359ac1.jpg': 'fig_6_1.png',
    'media_1795162260289_ce9247cc.jpg': 'fig_6_2.png',
    'media_1795162280241_d6282117.jpg': 'fig_6_3.png',
    'media_1795162298235_f3676ac1.jpg': 'fig_6_4.png',
    'media_1795162314837_17d7669e.jpg': 'fig_6_5.png',
    'media_1795162374360_884067da.png': 'fig_6_6.png',
    'media_1795162388437_de7638d0.jpg': 'fig_6_7.png',
    'media_1795162398478_8591cfc7.png': 'fig_6_8.png',
    'media_1795162448779_778c45f6.png': 'fig_6_9.png',
    'media_1795162457015_027a6413.png': 'fig_6_10.png',
    'media_1795162469893_18c38f51.jpg': 'fig_6_11.png',
    'media_1795162478890_a874dc33.png': 'fig_6_12.png',
    'media_1795162519757_62007b02.png': 'fig_6_13.png'
}

with open('scripts/build_full_report.py', 'r', encoding='utf-8') as f:
    content = f.read()

for orig, target_fig in mapping.items():
    pattern = r'\"C:/Users/Admin/[^\"]*' + orig + r'\"'
    replacement = f'os.path.join("Project_Report", "figures", "{target_fig}")'
    content = re.sub(pattern, replacement, content)

with open('scripts/build_full_report.py', 'w', encoding='utf-8') as f:
    f.write(content)

print("build_full_report.py successfully patched with local PNG figures.")

