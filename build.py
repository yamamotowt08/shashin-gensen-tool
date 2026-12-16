"""src/写真厳選ツール.html の部品（cdnjs から読むもの：Leaflet・JSZip）を vendor/ の中身に置き換えて、
dist/写真厳選ツール.html（ネットにつながなくても動く 1 つの HTML）を作る。

    python3 build.py
"""
import pathlib

HERE = pathlib.Path(__file__).resolve().parent
NAME = '写真厳選ツール.html'
CDN = 'https://cdnjs.cloudflare.com/ajax/libs'

LEAFLET_NOTICE = """/* Leaflet 1.9.4 https://leafletjs.com
 * (c) 2010-2023 Vladimir Agafonkin, (c) 2010-2011 CloudMade
 * BSD-2-Clause License https://github.com/Leaflet/Leaflet/blob/main/LICENSE */
"""


def vendor(name):
    # </script> がそのまま入っていると HTML が途中で切れるので逃がす
    return (HERE / 'vendor' / name).read_text(encoding='utf-8').replace('</script', '<\\/script')


def replace_once(html, old, new):
    if html.count(old) != 1:
        raise SystemExit(f'置き換える所が見つからない: {old[:80]}')
    return html.replace(old, new)


html = (HERE / 'src' / NAME).read_text(encoding='utf-8')
html = replace_once(html, f'<link rel="stylesheet" href="{CDN}/leaflet/1.9.4/leaflet.min.css">',
                    '<style>\n' + (HERE / 'vendor' / 'leaflet.min.css').read_text(encoding='utf-8') + '\n</style>')
html = replace_once(html, f'<script src="{CDN}/leaflet/1.9.4/leaflet.min.js"></script>',
                    '<script>\n' + LEAFLET_NOTICE + vendor('leaflet.min.js') + '\n</script>')
html = replace_once(html, f'<script src="{CDN}/jszip/3.10.1/jszip.min.js"></script>',
                    '<script>\n' + vendor('jszip.min.js') + '\n</script>')

out = HERE / 'dist' / NAME
out.parent.mkdir(exist_ok=True)
out.write_text(html, encoding='utf-8')
print(f'{out}  {out.stat().st_size / 1024:.0f} KB')

# 公開ページ（GitHub Pages は保管箱のいちばん上の index.html を出す）と、
# リリースに付ける英数字名のファイル（リリースは日本語のファイル名が使えない）
for extra in (HERE / 'index.html', HERE / 'dist' / 'shashin-gensen-tool.html'):
    extra.write_text(html, encoding='utf-8')
    print(extra)
