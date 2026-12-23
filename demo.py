"""Generate the standalone, offline visual comparison."""
from pathlib import Path
from pixels import rows, crop, unpack10


def pattern():
    # Five two-pixel stripes, then two padding bytes per row.
    colors = ("e84438", "ffbf38", "24be83", "256fc7", "943cd2")
    line = b"".join(bytes.fromhex(c) * 2 for c in colors)
    return (line + bytes(2)) * 6


def ramp(alignment):
    words = [value << 6 for value in range(0, 1024, 64)]
    return [[(unpack10(w, alignment) >> 2,) * 3 for w in words]] * 5


def graphic(image):
    w, h = len(image[0]), len(image)
    # Keep the same scale for both crops.
    svg = f'<svg viewBox="0 0 {max(w, 10)} {h}" shape-rendering="crispEdges">'
    for y, line in enumerate(image):
        for x, rgb in enumerate(line):
            svg += f'<rect x="{x}" y="{y}" width="1" height="1" fill="#{bytes(rgb).hex()}"/>'
    return svg + '</svg>'


def pair(number, title, note, left, right):
    panels = ""
    for label, image in (left, right):
        panels += f"<figure><figcaption>{label}</figcaption>{graphic(image)}</figure>"
    return f"<section><h2>{number:02}　{title}</h2><p>{note}</p><div>{panels}</div></section>"


def render():
    raw = pattern()
    rgb = rows(raw, 10, 6, 32)
    page = """<!doctype html><html lang="ja"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>画像バッファの読み方</title>
<style>
body{background:#f0f4f8;color:#14324a;font:16px/1.65 system-ui,sans-serif;margin:4% auto;padding:0 4%;max-width:850px}
h1{font-size:clamp(24px,4vw,34px)}h2{font-size:1.25em;margin:0;color:#065e69}
section{background:white;border-radius:14px;margin:24px 0;padding:4%;box-shadow:0 3px 9px #14324a0a}
div{display:grid;grid-template-columns:1fr 1fr;gap:4%}
figure{margin:0}figcaption{font-weight:600;margin-bottom:8px}
svg{width:100%;display:block;background:#e4eaf0}
@media(max-width:540px){div{grid-template-columns:1fr;gap:18px}}
</style><body><header>IMAGE BUFFER EXAMPLES　/　Python</header>
<h1>同じバイト列を、二通りに読む</h1>"""
    page += pair(1, "行の先頭を探す", "10画素 × 3バイトの後ろに2バイトの余白。30ずつ進むと、次の行で余白を色として読みます。",
                 ("30 B / 行で読む", rows(raw, 10, 6, 30)), ("32 B / 行で読む", rgb))
    page += pair(2, "先頭の成分を確かめる", "先頭画素は E8 44 38。赤と青の成分を入れ替えると、左端が青くなります。",
                 ("BGR と解釈", rows(raw, 10, 6, 32, "BGR")), ("RGB と解釈", rgb))
    page += pair(3, "右端の列を含める", "列番号は0始まり。列2から列7までを残すには終了位置を8にします。灰色は表示枠の余白です。",
                 ("[2:7]　5画素", crop(rgb, 2, 0, 7, 6)), ("[2:8]　6画素", crop(rgb, 2, 0, 8, 6)))
    page += pair(4, "10ビットの位置を合わせる", "0から960まで64刻みの値を上位寄せしました。下位10ビットだけを読むと、この例ではすべて0です。",
                 ("下位10ビット", ramp("low")), ("上位10ビット", ramp("high")))
    return page + "</body></html>"


if __name__ == "__main__":
    with Path(__file__).with_name("comparison.html").open("w", encoding="utf-8", newline="\n") as f:
        f.write(render() + "\n")
