"""Prepares the images and web fonts the site serves.

    python3 _tools/assets.py <path to the Synaxis app repository> [what ...]

`what` is any of: covers headpiece mark page shots sources fonts. With none given, all are made.
The app repository is only read. Needs Pillow; `fonts` also needs fonttools and brotli.

The folder name starts with an underscore so that GitHub Pages does not publish it.
"""
import hashlib, os, random, re, shutil, sys
from PIL import Image

SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
APP = sys.argv[1]
WHAT = set(sys.argv[2:]) or {"covers", "headpiece", "mark", "page", "shots", "sources", "fonts"}
RES = APP + "/androidApp/src/main/res/drawable-nodpi/"
FONTS = APP + "/sharedUI/src/commonMain/composeResources/font/"
PARCHMENT = (248, 240, 223)                      # #f8f0df, the page's base colour


def out(*parts):
    p = os.path.join(SITE, *parts)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    return p


def kb(p):
    return "%d KB" % round(os.path.getsize(p) / 1024)


def book_order():
    """The books in the order of the app's home screen: (id, English name)."""
    hs = open(APP + "/sharedUI/src/commonMain/kotlin/com/minahsamy/synaxis/home/HomeServices.kt", encoding="utf-8").read()
    blk = hs[hs.index("private val services"):]
    if "private val tools" in blk: blk = blk[:blk.index("private val tools")]
    order = re.findall(r'"(\w+)" to mapOf\(\s*"english" to "([^"]+)"', blk)[:12]
    assert len(order) == 12, order
    return order


# ---------- the twelve covers: half the width of the app's originals
if "covers" in WHAT:
    for sid, name in book_order():
        im = Image.open(RES + "book_%s.webp" % sid).convert("RGB").resize((427, 640), Image.LANCZOS)
        p = out("img", "covers", sid + ".webp"); im.save(p, "WEBP", quality=82, method=6)
        print("cover   %-12s %-11s %s" % (sid, name, kb(p)))

# ---------- the headpiece's five pieces, as the app ships them (white on transparent, used as CSS masks)
if "headpiece" in WHAT:
    for n in range(1, 6):
        p = out("img", "headpiece", "%d.png" % n); shutil.copyfile(RES + "header%d_white.png" % n, p)
        print("headpiece %d  %s  %s" % (n, Image.open(p).size, kb(p)))

# ---------- the mark, from logo.png
if "mark" in WHAT:
    logo = Image.open(os.path.join(SITE, "logo.png")).convert("RGBA")
    for px in (192, 384):
        p = out("img", "mark-%d.webp" % px); logo.resize((px, px), Image.LANCZOS).save(p, "WEBP", quality=88, method=6)
        print("mark    %d px  %s" % (px, kb(p)))
    for px in (48, 180):                         # browser tab and home-screen icons: the mark on the parchment colour
        bg = Image.new("RGBA", (px, px), PARCHMENT + (255,))
        m = logo.resize((round(px * .86),) * 2, Image.LANCZOS); o = (px - m.size[0]) // 2
        bg.alpha_composite(m, (o, o))
        p = out("img", "icon-%d.png" % px); bg.convert("RGB").save(p, "PNG", optimize=True)
        print("icon    %d px  %s" % (px, kb(p)))

# ---------- the manuscript page: the right-hand page of the photograph of BnF Copte 69 already on the site
if "page" in WHAT:
    im = Image.open(os.path.join(SITE, "img", "web", "header_source.jpeg")).convert("L").crop((610, 44, 1192, 1014))
    p = out("img", "ms-page.jpg"); im.save(p, "JPEG", quality=88, optimize=True, progressive=True)
    print("page    %s  %s" % (im.size, kb(p)))

# ---------- screenshots, from the ones already on the site (img/web/)
if "shots" in WHAT:
    def web(name): return Image.open(os.path.join(SITE, "img", "web", name)).convert("RGB")
    def four_five(im, x0=0):                     # 4:5 from the top, from x0 to the right edge
        w = im.size[0] - x0; return im.crop((x0, 0, im.size[0], round(w * 5 / 4)))
    shots = {
        "structure": four_five(web("crowning_sidebar.png"), 250),      # the sidebar only
        "variants": four_five(web("recon.png")),
        "depth": four_five(web("vespers_canon.png")),
        "scripture": four_five(web("bible_sidebar.png"), 243),         # the sidebar only
        "calendar": four_five(web("calendar.jpg")),
    }
    wd = web("widget.png")                       # the widget, centred on its own background colour
    canvas = Image.new("RGB", (704, 880), wd.getpixel((2, 2)))
    ww = round(704 * .82); wd = wd.resize((ww, round(ww * wd.size[1] / wd.size[0])), Image.LANCZOS)
    canvas.paste(wd, ((704 - ww) // 2, (880 - wd.size[1]) // 2)); shots["widgets"] = canvas
    for name in ("presentation", "presenter"):
        im = web(name + ".png"); shots[name] = im.resize((1040, round(1040 * im.size[1] / im.size[0])), Image.LANCZOS)
    # the footnote over its hymn, for Bridging the Gap: from the top to the clear band under the two lines below the note
    shots["footnote"] = web("footnotes.jpg").crop((0, 0, 741, 604))
    for name, im in shots.items():
        p = out("img", "shots", name + ".webp"); im.save(p, "WEBP", quality=84, method=6)
        print("shot    %-13s %-12s %s" % (name, im.size, kb(p)))

# ---------- the deck of sources.
# Mina's screenshots are in sources/. Every one is looked at and cropped by eye; the box is kept here against the
# file's SHA-1 (first ten characters), in the file's own pixels. A file with no box here stops the script.
CROPS = {
    "79b34949f8": (10, 8, 884, 1244),      # Arabic page with a library stamp, black and white
    "9ec6aef3eb": (8, 8, 1148, 1552),      # Arabic and Coptic page with rubrics, colour
    "2fbbe7b9ba": (12, 8, 966, 1396),      # Coptic with Arabic beside it, black and white; without the dark right edge
    "58077b2616": (6, 2, 952, 1404),       # interlaced cross, black and white
    "5d612422d4": (6, 4, 944, 1550),       # page with a red headpiece, colour; without the strip of the next leaf on its right
    "bc708a3a93": (20, 28, 922, 1500),     # Coptic page with an Arabic heading, colour; without the gutter or the dark notch
    "0de2830b9c": (8, 6, 1022, 1648),      # braided headpiece and a bird initial, colour; carries the Vatican Library's watermark
    "65b70507aa": (6, 6, 1020, 1486),      # Coptic and Arabic page with a braided rule, colour; carries the Vatican Library's watermark
    "cf1a07ca3b": (6, 6, 928, 1452),       # opening of Genesis with a headpiece, black and white
    "074ab029cc": (14, 4, 920, 1380),      # photograph of a page with arches and a bird-and-vine border, colour
    "d1aec7c107": (6, 6, 1024, 1514),      # interlaced headpiece over Arabic, with a bird-headed initial, black and white
    "cb9a695b72": (8, 8, 1262, 1826),      # headpiece with a knotted cross, red and black text, a bird on the initial, colour
    "58366ddc45": (6, 6, 990, 1562),       # rope headpiece in red, green and yellow with a bird, colour; without the page's right edge
    "fa65ef3eb2": (10, 14, 840, 1482),     # braided snake headpiece and an animal initial, black and white; without the dark top edge
    "e92cb256ad": (6, 6, 1020, 1490),      # photocopied page, Coptic with Arabic and a bird in the margin
    "ec1e5185b3": (6, 6, 1076, 1600),      # gold and red headpiece with a bird in the margin, colour; without the darker strip on its right
    "888396f7a4": (6, 6, 906, 1580),       # red and black headpiece over a Theotokia, colour; without the white notch on its right edge
    "8f80659671": (6, 6, 1092, 1424),      # photocopied headpiece with two crosses; without the half line cut off at the bottom
    "da3d95c6ff": (6, 6, 896, 1326),       # red and black interlace headpiece over Arabic, colour
    "397aacd2be": (6, 12, 774, 1294),      # plain page of Greek in a Coptic hand with Arabic, black and white; without the dark top edge
}
TOP = "58077b2616"                           # the interlaced cross lies on top, shown whole (Mina, 30 Dec 2026)
CARD_W, CARD_H, SERVE_W = 112, 170, 448     # the card's box in CSS px; the width served (four times the card)

if "sources" in WHAT:
    src = os.path.join(SITE, "sources")
    files = sorted(f for f in os.listdir(src) if f.lower().endswith((".png", ".jpg", ".jpeg", ".webp")))
    sha = {f: hashlib.sha1(open(os.path.join(src, f), "rb").read()).hexdigest()[:10] for f in files}
    missing = [(f, sha[f]) for f in files if sha[f] not in CROPS]
    assert not missing, "not yet cropped by eye: %r" % missing
    files.sort(key=lambda f: sha[f] == TOP)      # the order they were added in, with the chosen top card last
    dest = os.path.join(SITE, "img", "sources")
    if os.path.isdir(dest): shutil.rmtree(dest)
    rnd = random.Random(20261230); total = 0; lines = []
    for n, f in enumerate(files, 1):
        im = Image.open(os.path.join(src, f)).convert("RGB").crop(CROPS[sha[f]])
        w, h = im.size
        ch = min(CARD_H, CARD_W * h / w); cw = ch * w / h             # fits the box, keeping the image's own proportions
        if w > SERVE_W: im = im.resize((SERVE_W, round(SERVE_W * h / w)), Image.LANCZOS)
        p = out("img", "sources", "%02d.webp" % n); im.save(p, "WEBP", quality=80, method=6); total += os.path.getsize(p)
        tilt, rise = rnd.uniform(-1.6, 1.6), rnd.randint(-6, 0)
        lines.append('      <div class="c" style="--w:%.1fpx;--h:%.1fpx;--r:%.1fdeg;--y:%dpx"><img src="img/sources/%02d.webp" width="%d" height="%d" alt="" loading="lazy" decoding="async"></div>'
                     % (cw, ch, tilt, rise, n, im.size[0], im.size[1]))
        print("source  %02d  %s  %-11s %s" % (n, sha[f], im.size, kb(p)))
    print("sources: %d cards, %d KB together. The deck's markup, bottom card first:" % (len(files), total // 1024))
    open(os.path.join(SITE, "_tools", "deck.html"), "w", encoding="utf-8").write("\n".join(lines) + "\n")
    print("  written to _tools/deck.html; paste it inside <div class=\"deck\"> in index.html")

# ---------- web fonts: the app's own files, cut down to what the pages use
if "fonts" in WHAT:
    from fontTools import subset
    pages = "".join(open(os.path.join(SITE, f), encoding="utf-8").read() for f in ("index.html", "contact.html", "privacy.html"))
    def chars_in(lang):                          # every character inside an element marked with this language
        found = set()
        for m in re.finditer(r'<(\w+)[^>]*\blang="%s"[^>]*>(.*?)</\1>' % lang, pages, re.S):
            found |= set(re.sub(r"<[^>]+>", "", m.group(2)))
        return found
    LATIN = set(map(chr, range(0x20, 0x7F))) | set(map(chr, range(0xA0, 0x100))) | set("ıŒœ\u2002\u2003\u2009‐‑‒–—―‘’‚“”„†‡•…′″‹›⁄€™−")
    plan = [
        # (source, served as, characters, OpenType features kept)
        ("lin_libertine.ttf", "libertine.woff2", LATIN, ["kern", "liga", "onum", "lnum", "smcp", "c2sc", "ccmp", "locl"]),
        ("cinzel.otf", "cinzel.woff2", set(map(chr, range(0x20, 0x7F))) | set("\u00a0·–—‘’“”•…"), ["kern", "liga", "lnum", "ccmp"]),
        ("dihjauti_bold.otf", "dihjauti-bold-wordmark.woff2", set("ⲤⲨⲚⲀⲜⲒⲤ"), ["kern"]),
        ("antinoou.ttf", "antinoou.woff2", chars_in("cop") | set(" \u00a0"), ["*"]),
        ("scheherazade_new.ttf", "scheherazade.woff2", chars_in("ar") | set(" \u00a0"), ["*"]),
    ]
    total = 0
    for source, served, chars, feats in plan:
        o = subset.Options(); o.flavor = "woff2"; o.layout_features = feats; o.name_IDs = [0, 1, 2, 13, 14]; o.notdef_outline = True
        o.desubroutinize = True; o.hinting = False
        f = subset.load_font(FONTS + source, o)
        s = subset.Subsetter(o); s.populate(unicodes=sorted(ord(c) for c in chars if ord(c) >= 0x20)); s.subset(f)
        p = out("fonts", served); subset.save_font(f, p, o); total += os.path.getsize(p)
        have = set(f.getBestCmap()); lacking = sorted(c for c in chars if ord(c) >= 0x20 and ord(c) not in have)
        print("font    %-30s %4d characters  %s%s" % (served, len(have), kb(p), ("  NOT IN THE FONT: " + " ".join("U+%04X" % ord(c) for c in lacking)) if lacking else ""))
    print("fonts: %d KB together" % (total // 1024))
