"""Checks the pages against their sources. Run it after any edit to the pages.

    python3 _tools/check.py <path to the Synaxis app repository>

It checks, and prints one line for each:
  - the order and names of the books against the app's home screen;
  - the titles and verses of the psalm against the app's files (with Mina's two edits);
  - every "Now" or "Yours" wording in _docs/copy-sheet.md against index.html;
  - that the pages load nothing from another host, and that every file they name exists;
  - the contact form's address and field names;
  - text contrast on the darkest part of the parchment;
  - the weight of the first view and of the whole home page.
Exits with 1 if anything fails. Needs Pillow for the contrast check only.
"""
import html, json, os, re, sys

SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
APP = sys.argv[1]
bad = 0


def report(ok, what, detail=""):
    global bad
    if not ok: bad += 1
    print("%s  %s%s" % ("ok  " if ok else "FAIL", what, (": " + detail) if detail else ""))


def read(name):
    return open(os.path.join(SITE, name), encoding="utf-8").read()


def text_of(fragment):
    """The text a reader sees: tags and comments removed, entities resolved, spaces collapsed."""
    t = re.sub(r"<!--.*?-->", " ", fragment, flags=re.S)
    t = re.sub(r"</?(?:a|span|b|i|em|strong)\b[^>]*>", "", t)          # tags inside a sentence leave no gap
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", t)).split())


index = read("index.html")
plain = lambda s: s.replace("\u2019", "'")                       # the pages set apostrophes curly; the sheet may have them straight
seen = plain(text_of(index))

# ---------- the books
hs = open(APP + "/sharedUI/src/commonMain/kotlin/com/minahsamy/synaxis/home/HomeServices.kt", encoding="utf-8").read()
blk = hs[hs.index("private val services"):]
if "private val tools" in blk: blk = blk[:blk.index("private val tools")]
order = re.findall(r'"(\w+)" to mapOf\(\s*"english" to "([^"]+)"', blk)[:12]
wall = re.findall(r'<li class="cover"><img src="img/covers/(\w+)\.webp"[^>]*><span>([^<]+)</span></li>', index)
report(wall == order, "the wall: twelve covers in the app's order, with the app's names", "" if wall == order else "%r" % (wall,))

# ---------- the languages: those the twelve books come in, no more and no fewer.
# Mina's sentence names the languages of translation and leaves Coptic out; every one of the twelve has Coptic.
JSON = APP + "/sharedLogic/src/commonMain/resources/Json"
stems = set()
for book_id, _ in order:
    stems |= {f[:-5] for f in os.listdir(os.path.join(JSON, book_id)) if f.endswith(".json")}
in_app = {s.split("-")[0].capitalize() for s in stems}                   # english-us and english-au are both English
KNOWN = in_app | {"English", "Coptic", "Arabic", "French", "Dutch", "Polish", "Greek", "German", "Italian", "Spanish", "Portuguese", "Swedish", "Amharic"}
intro = text_of(re.search(r'<h2 class="sect">Languages</h2>.*?<p class="intro">(.*?)</p>', index, flags=re.S).group(1))
naming = [s for s in re.split(r"(?<=\.)\s+", intro) if "English" in s]                 # the sentence that names them; "Coptic communities" is not one
intro = naming[-1] if naming else ""
on_page = [w for w in re.findall(r"[A-Za-z]+", intro) if w in KNOWN]
both_englishes = {"english-us", "english-au"} <= stems
every_book_has_coptic = all(os.path.exists(os.path.join(JSON, b, "coptic.json")) for b, _ in order)
wanted = in_app - {"Coptic"} if "Coptic" not in on_page and every_book_has_coptic else in_app
report(set(on_page) == wanted and len(on_page) == len(wanted) and ((" US " in " " + re.sub(r"[^A-Za-z]", " ", intro) + " " and " AU " in " " + re.sub(r"[^A-Za-z]", " ", intro) + " ") == both_englishes),
       "the languages named are those of the twelve books in the app", ", ".join(on_page) + (" | the app: " + ", ".join(sorted(wanted)) if set(on_page) != wanted else ""))

# ---------- the psalm
J = APP + "/sharedLogic/src/commonMain/resources/Json/psalmody/"
def load(fn):
    return json.loads(re.sub(r",(\s*[}\]])", r"\1", open(J + fn, encoding="utf-8").read()))["psalms148To150"]
P = {k: load(fn) for k, fn in (("en", "english-us.json"), ("co", "coptic.json"), ("ar", "arabic.json"))}
report(">%s</p>" % html.escape(P["en"]["displayName"]) in index and ">%s</p>" % html.escape(P["en"]["psalm148"]["displayName"]) in index,
       "the psalm's two titles", "%s / %s" % (P["en"]["displayName"], P["en"]["psalm148"]["displayName"]))
verses = re.findall(r'<p class="en">(.*?)</p><p class="cop" lang="cop">(.*?)</p><p class="ar" lang="ar">(.*?)</p>', index)
ok = len(verses) == 3
for n, v in enumerate(verses[:3]):
    en = P["en"]["psalm148"]["content"][n].replace("\u00a0\u2022 Alleluia.", " Alleluia.")            # Mina: no interpunct before "Alleluia"
    ar = P["ar"]["psalm148"]["content"][n]; k = ar.rindex("\u060c"); ar = ar[:k + 1] + "\u00a0\u061e" + ar[k + 1:]   # Mina: the app's separator after "Alleluia"
    ok = ok and tuple(html.unescape(x) for x in v) == (en, P["co"]["psalm148"]["content"][n], ar)
report(ok, "the three verses in English, Coptic and Arabic, character for character")

# ---------- the English, against the copy sheet
sheet = read("_docs/copy-sheet.md")
slots = re.findall(r"^### (\d+)\. (.*?)\n(.*?)(?=^### |^## |\Z)", sheet, flags=re.S | re.M)
missing = []
for num, title, body in slots:
    now = re.search(r"^Now: > (.*)$", body, flags=re.M); yours = re.search(r"^Yours:[ \t]*(\S.*)$", body, flags=re.M)
    want = (yours.group(1) if yours else None) or (now.group(1) if now else None)
    if not want or want.strip().lower() in ("none", "keep") and not now: continue
    if want.strip().lower() == "keep": want = now.group(1)
    if want.strip().lower() == "none": continue
    for piece in [p.strip() for p in want.split(" · ")] if num == "21" else [want.strip()]:
        if plain(" ".join(piece.split())) not in seen: missing.append("%s (%s)" % (num, title))
report(not missing, "the wording of %d copy-sheet slots is on the page as written" % len(slots), ", ".join(missing))

# ---------- nothing from another host; every file named exists
for page in ("index.html", "contact.html", "privacy.html"):
    src = read(page)
    refs = re.findall(r'<(?:img|link|script|source|use)\b[^>]*?\b(?:src|href)="([^"]+)"', src) + re.findall(r'srcset="([^"]+)"', src)
    files = set()
    for r in refs:
        for part in r.split(","):
            u = part.strip().split(" ")[0]
            if u and not u.startswith("#"): files.add(u.split("?")[0])
    outside = sorted(u for u in files if re.match(r"(https?:)?//", u))
    absent = sorted(u for u in files if not re.match(r"(https?:)?//", u) and not os.path.exists(os.path.join(SITE, u)))
    report(not outside and not absent and "<script" not in src, "%s loads %d files, all its own, and runs no script" % (page, len(files)), " ".join(outside + absent))
css = read("style.css")
urls = set(re.findall(r"url\(([^)]+)\)", css))
report(all(os.path.exists(os.path.join(SITE, u)) for u in urls) and "@import" not in css, "style.css names %d files, all present" % len(urls),
       " ".join(u for u in urls if not os.path.exists(os.path.join(SITE, u))))

# ---------- the contact form
c = read("contact.html")
report('<form action="https://formspree.io/f/xkgwnnql" method="POST">' in c and sorted(re.findall(r'<(?:input|textarea)[^>]*\bname="(\w+)"', c)) == ["email", "message", "name"],
       "the contact form posts to the same Formspree address, with the fields name, email and message")

# ---------- contrast on the darkest part of the parchment
# The ground is built as the browser builds it: the three tiles at their CSS sizes, multiplied over the base colour.
# It is then blurred to the size of a word (a foxing spot smaller than a letter does not hide a word), and the
# shadow at the page's edge is added at the strength it has where text begins (about 9 %).
try:
    from PIL import Image, ImageChops, ImageFilter
    def lum(rgb):
        f = lambda v: v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
        r, g, b = (f(x / 255) for x in rgb); return 0.2126 * r + 0.7152 * g + 0.0722 * b
    def ratio(a, b):
        la, lb = sorted((lum(a), lum(b)), reverse=True); return (la + 0.05) / (lb + 0.05)
    def colour(name):
        h = re.search(r"--%s:#([0-9a-f]{6})" % name, css).group(1); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
    N = 1500; ground = Image.new("RGB", (N, N), (0xF8, 0xF0, 0xDF))
    for tile, css_px in (("grain", 400), ("mottle", 1130), ("clouds", 1500)):
        one = Image.open(os.path.join(SITE, "img", "parchment-%s.jpg" % tile)).convert("RGB").resize((css_px, css_px), Image.LANCZOS)
        layer = Image.new("RGB", (N, N))
        for x in range(0, N, css_px):
            for y in range(0, N, css_px): layer.paste(one, (x, y))
        ground = ImageChops.multiply(ground, layer)
    ground = Image.blend(ground.filter(ImageFilter.GaussianBlur(10)), Image.new("RGB", (N, N), (122, 88, 44)), .09).resize((N // 4, N // 4), Image.BOX)
    worst = min(ground.getdata(), key=lum)
    need = {"ink": 7, "muted": 4.5}; got = {k: ratio(colour(k), worst) for k in ("ink", "muted", "rubric", "anti")}
    report(all(got[k] >= v for k, v in need.items()), "contrast on the darkest parchment (#%02x%02x%02x)" % worst,
           "ink %.1f:1 (needs 7), muted %.1f:1 (needs 4.5); not required: links %.1f:1, alternate verses %.1f:1" % (got["ink"], got["muted"], got["rubric"], got["anti"]))
except ImportError:
    print("skip  contrast (Pillow is not installed)")

# ---------- weight
def size(*names): return sum(os.path.getsize(os.path.join(SITE, n)) for n in names)
imgs = sorted(set(u.split(" ")[0].split("?")[0] for u in re.findall(r'<img[^>]*?\bsrc="([^"]+)"', index)))
lazy = set(re.findall(r'<img[^>]*?\bsrc="([^"]+)"[^>]*loading="lazy"', index))
fonts = sorted(set(re.findall(r"url\((fonts/[^)]+)\)", css))); tiles = sorted(u for u in urls if u.startswith("img/parchment"))
first = size("index.html", "style.css", *fonts, *tiles, *[i for i in imgs if i not in lazy])
whole = first + size(*[i for i in imgs if i in lazy], *[u for u in urls if u.startswith("img/headpiece")])
report(first < 1_000_000 and whole < 3_000_000, "weight", "first view %d KB (under 1000), whole home page %d KB (under 3000)" % (first // 1024, whole // 1024))

print("\n%s" % ("All checks pass." if not bad else "%d check(s) failed." % bad))
sys.exit(1 if bad else 0)
