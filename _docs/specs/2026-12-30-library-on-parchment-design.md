# Synaxis website redesign: the Library on parchment

Date: 2026-12-30
Status: approved by Mina and built on 30 December 2026, on the branch `library-on-parchment`. Not committed, not live.
The wording is still the live site's, as a stand-in, until the copy sheet is filled in.
Mockup: `.superpowers/brainstorm/46661-1798588508/content/library-parchment-v17.html`
Copy sheet: `_docs/copy-sheet.md`

## Why

The current site borrows the app's colours and typeface but is laid out like a stock
software landing page: a bar of pill buttons, a headline beside a screenshot, small
spaced-out labels over every heading, feature rows alternating left and right, blocks
that fade up on scroll, and a general-purpose component library underneath. The app's
real character (painted covers, the interlaced headpiece, Coptic lettering, prayers in
three languages) appears only inside screenshots.

The redesign builds the page out of the app's own artwork, type and texts.

## What the site is for

A front door and a showcase of the craft. The emphasis is scholarship: bringing what
scholars know about these prayers to the people who pray them. It is not a sales page.

## Principles

1. **Made of the app.** Every ornament, typeface and prayer on the page comes from the
   app or its manuscript sources. Nothing is invented in a "Coptic style".
2. **No invented facts.** Shelfmarks, dates, citations and liturgical texts are copied
   from the app's files or supplied by Mina. Where a fact is missing, the page says less.
3. **The English is Mina's.** Claude writes no copy for the pages. Every title and
   sentence comes from the copy sheet, where Mina keeps the live site's wording or
   writes new wording. For titles, Claude suggests and Mina picks.
4. **Decoration over machinery.** No component library, no kicker labels, no scroll
   animation, no script.
5. **Nothing the current site highlights is lost.** Every feature it presents has a
   place on the new page (see the table below).
6. **Plain files.** Static HTML and one hand-written stylesheet, as now.

## Decisions made

- Books appear in the order of the app's home screen.
- Antinoou and Dihjauti may be served as web fonts.
- The app stores are linked with Apple's and Google's official badges.
- The section on scholarship is titled "The Manuscript Tradition and Scholarship" (Mina,
  30 December 2026; before that, "Bridging the Gap Between Scholarship and the Coptic
  Faithful", a phrase that now opens its introduction). It shows no prayer and no
  headpiece. Its order is Mina's: introduction, deck, wording, screenshot of a footnote.
- The sources are shown as a deck of cards spread in a single line, made from images
  of book covers and manuscript pages that Mina provides. No citations are listed. One
  sentence says there are more than eighty and that the number keeps climbing.
- The deck holds about twenty cards: a selection, not one card per source.
- The interlaced cross lies on top of the deck, the one card that shows whole. The
  others lie in the order Mina added them.
- The two pages from the Vatican Library stay in the deck, watermark and all. Mina has
  permission to publish them.
- The manuscript section comes directly after the section on scholarship.
- The three verses carry two edits of Mina's: the English has no interpunct before
  "Alleluia", and the Arabic has the app's separator (؞) after "Alleluia".
- The app's end-of-section ornament follows the third verse, with its two dots in the
  page's red in place of the app's pink.
- Each source image is looked at and cropped by eye, and kept sharp.
- The three verses beside the manuscript page are justified, by the browser alone.
  The app's Coptic hyphenation and Arabic kashida are not brought over.
- The manuscript section is titled "Design" (Mina, 30 December 2026, picked from four
  suggestions; before that, "Inspired by the Manuscript Tradition", which sat too close to
  the new title of the section before it). It shows the
  manuscript's page beside the same text as Synaxis sets it. The logo's source leaf is
  not shown or mentioned.
- The ornament under each title is a roundel holding a cross, drawn from a manuscript
  detail Mina supplied, between two tapering hairlines. Its colours are settled: a
  rubric cross, ink fields, and a pale ring. The app's wavy line is not used.
- The live site's opening sentence ("Synaxis includes the services…") is not used.
- The control for the web app is a filled button, not an outline: ink, with a globe and the
  label, the same height, border and corners as the badges beside it. Mina asked for it to
  look more like a button and left the choice to Claude. Send on the contact page is the
  same button.
- The footer does not name the typefaces.

## Scope

In scope:

- `index.html`, rebuilt.
- `style.css`, rewritten.
- `contact.html` and `privacy.html`, restyled. They share the stylesheet, so they must
  change with it. The Formspree form keeps its action and field names.
- New image and font files (listed under Assets).

Out of scope:

- `extension_hymns.html`, `extension_synaxarion.html` (separate Bootstrap pages).
- The `www` DNS record and HTML caching in Cloudflare (dashboard changes).
- A dark theme, per-book pages, a full bibliography page.
- Deleting the old screenshots in `img/` that the new page no longer uses.

## The home page, top to bottom

Titles in brackets are not settled; they are picked in the copy sheet.

1. **Brand.** The roundel (96 px), the wordmark ⲤⲨⲚⲀⲜⲒⲤ in Dihjauti Bold, and one line
   in Cinzel. Centred. No navigation bar.
2. **The wall.** All twelve covers in a 6 × 2 grid, each with its name on a translucent
   band across the lower part, as on the app's home screen. Order, from the app:
   Agpia, Psalmody, Incense, Eucharist, Pascha, Basin, Kneeling, Unction, Veneration,
   Baptism, Matrimony, Funeral.
3. **Opening line and store badges.** One line from Mina, or none, then a row of four:
   the App Store badge, the Mac App Store badge, the Google Play badge, and a filled
   button of the same height for the web app.
4. **The Manuscript Tradition and Scholarship.** A short introduction, the deck of
   sources in a single line, a few lines of wording, then a screenshot of a footnote in
   the app.
5. **Design.** A short introduction, then the manuscript
   page beside the same text in Synaxis (described below).
6. **Features.** Six screenshots in two rows of three, each with a title and
   a few lines: Structure, Variants, Revival, Scripture, Calendar, Widgets.
7. **Presenting.** A short introduction, then two wide screenshots side by side: what
   the congregation sees and what the presenter sees.
8. **Languages.** One short paragraph: whom Synaxis is for, the languages available, and a
   line that links to Contact. (The design had a table of the twelve books with the
   languages of each; Mina dropped it on 30 December 2026.)
9. **Footer.** Ornament, wordmark, the four store controls again, and links to Contact
   and Privacy.

Sections 4 to 8 open with a title in Cinzel and the roundel ornament. A section whose
title is left empty opens with the ornament alone. All five titles are now chosen.

### The manuscript page and the same text in Synaxis

Left: page 21 of Paris, BnF, Copte 69, cropped from the photograph already on the site.
The page has the interlaced headpiece, the titles of the Fourth Praise and Psalm 148 in
Coptic and Arabic, and the first three verses of the psalm in Coptic with Arabic beside
them.

Right: the same text, set as the app sets it and built in HTML on the parchment. The
app's headpiece carries the app's title for the section ("Fourth Praise") between its
corner drops; "Psalm 148" follows; then the same three verses in English, Coptic and
Arabic, the second verse in the antiphonal colour. Titles and verses are the app's own
strings, with two edits that Mina asked for:

- English: the interpunct before "Alleluia" is removed in all three verses. The one
  after it stays. ("Praise the Lord from the heavens. Alleluia. • Praise him in the
  heights.")
- Arabic: the app's Arabic separator, ؞ (U+061E), is added after "Alleluia" in all three
  verses. It is written as the app's Arabic texts write it: the comma kept, a no-break
  space before the mark, a space after.

The app's own psalmody files are unchanged, so in these two details the site differs
from the app until the app's text is edited too.

After the third verse comes the ornament the app draws at the end of a section
(`SeparatorView`): an S-curve in ink between two dots, the whole at half opacity,
170 × 34 px. The curve and its proportions are the app's. The dots are rubric, not the
app's pink, which is Mina's choice. The app has nothing named SectionFooter; this is its
only end-of-section ornament.

The proportions are the app's own:

- English is set at 1.1 times the base size; Coptic and Arabic at the base size. With
  a base of 17 px that is 18.7 px, 17 px and 17 px.
- The three columns are equal in width, with 0.8 of the base size between them (the
  app's 16 dp at its 20 sp base): 13.6 px.
- "Psalm 148" sits close under "Fourth Praise", 30 px from centre to centre, inside
  the space between the headpiece's two drops.

The app justifies every column. It hyphenates English, breaks Coptic words by its own
rule (`CopticHyphenator`), and fills Arabic lines with kashida. The site justifies
with the browser alone, as the mockup does: English is hyphenated, Coptic and Arabic
are stretched at the word spaces, and a few lines come out loose. Mina has accepted
that.

The two are aligned at the top and come out at about the same height.

### The ornament under titles

A roundel between two ink hairlines that taper outwards, 378 × 48 px, drawn as inline
SVG. It is redrawn from the manuscript detail Mina supplied
(`_docs/reference/ornament-cross-source.png`), taking only what lies inside its circle:

- a pale ring with ink edges encloses it;
- inside, a rubric cross of four equal arms, each arm flanked by pale straps and
  carrying two pale dots;
- a small pale square with an ink dot at the crossing;
- the four fields between the arms are ink, each with one pale dot.

The source is a black-and-white photograph. The colours, confirmed by Mina, are the
page's own: rubric for the cross, ink for the fields, and the pale of the parchment for
the ring, the straps and the dots. The drawing is kept at
`_docs/reference/ornament-roundel.svg`. It also opens the footer.

### The deck of sources

About twenty cards: a selection of the sources, not one card for each. Each card is a
book cover or a manuscript page, inside a box of 112 × 170 px. All the cards lie in one
line across the page, each overlapping the one before, with a slight tilt and rise that
varies from card to card. The line always fills the width, so the strip of each card
that shows depends on the count and the screen: with twenty cards, about 50 px of each
on a desktop and about 12 px on a phone. The last card shows whole.

Mina supplies the images as screenshots in `sources/` at the root of the repository.
Each image is looked at and cropped by eye: to the leaf or the cover alone, without
scanner bed, window frame or neighbouring page. A scan that sits crooked is turned
straight first; none of the current twenty needs it. The crop box and any turn are
recorded against the file. A card keeps its image's own proportions inside a box of 112 × 170 px, so cards
differ a little in width and height. The mockup keeps each crop at the screenshot's own
resolution: 768 to 900 px wide for a card about 110 px wide on the page. Each image
takes the place of a blank placeholder card, from the top of the deck down. All twenty
cards now have their image; none is a placeholder.

`sources/` holds raw inputs. The site serves only the reduced copies, from
`img/sources/`. If `sources/` is committed under that name, GitHub Pages publishes the
raw screenshots too; ignoring it in git, or renaming it with a leading underscore,
prevents that. Which of these is Mina's choice.

The deck sits inside the section on scholarship, under its introduction, and has no
title of its own.

### Where the current site's content goes

| Current site | New page |
|---|---|
| Hero | Brand, the wall, store badges |
| Heritage | Design (the manuscript section) |
| Scholarship | The Manuscript Tradition and Scholarship: introduction, the deck of sources, the footnote screenshot |
| Structure, Variants, Depth, Scripture, Calendar, Widgets | The six features |
| Presenting | Presenting |
| Languages | The books and their languages |
| Get Synaxis | Store badges under the opening line, and again in the footer |

Two current images are replaced by something made on the page: the home-screen shot by
the wall of covers, and the app screenshot beside the manuscript by the same text built
in HTML. The footnotes screenshot, first dropped, is back in the section on scholarship (see the
end of this document). "Depth" had two screenshots; the new page keeps one.

## Contact and privacy pages

Same parchment and type. A small roundel and wordmark at the top link home; the footer
closes the page. Contact keeps its three reasons to write and its form: fields are ink
hairlines on the parchment with small-caps labels, and Send is the site's filled button.
Privacy keeps its two sentences and its Labs links.

## Visual system

**Ground.** Three texture tiles multiplied over a base colour (`#f8f0df`): fine grain
(400 px), mottling with foxing (1130 px) and broad clouding (1500 px). Their sizes share
no common factor, so the pattern does not visibly repeat. An inset shadow darkens the
page edges. The mockup's "Full" strength is the default.

**Colour.**

| Role | Value | Used for |
|---|---|---|
| Ink | `#231b13` | Text, ornament |
| Muted | `#524631` | Captions, secondary text (darkened from `#62553f` at build time to keep 4.5:1 on the darkest parchment) |
| Rubric | `#8a2318` | Links, the cross in the ornament (the logo's red) |
| Antiphonal | `#8f4a00` | Alternate verses |
| Rule | ink at 26% | Hairlines |

**Type.** Five faces, all from the app.

| Face | Used for |
|---|---|
| Linux Libertine | All running text, 20 px, old-style figures, true small caps |
| Cinzel | Titles, cover names, book names |
| Dihjauti Bold | The wordmark only |
| Antinoou | Coptic |
| Scheherazade New | Arabic |

The app ships no Libertine italic, so the site uses none and turns off synthesised
italics and bold.

**Ornament.** The headpiece is assembled from the app's five pieces and tinted as ink
through a CSS mask; the middle piece repeats to fill any width. It is used once, where
the app uses it: above the psalm in the manuscript section. The band
stays at or under 73 px tall, which the 300 px source pieces cover sharply on any
screen, so no vector redrawing is needed.

**Screenshots.** Framed exactly like the covers (8 px corners, the same soft shadow), so
the two read as one family. The six feature shots are cropped to 4:5 from the top. Each
sits above a Cinzel title and one sentence; there are no cards or boxes around them.

**Store badges.** Apple's and Google's artwork, unaltered, all at one height (46 px),
with the clear space each company's guidelines ask for. The web control is the site's own
filled button at the same height.

The guidelines were read again at build time (30 December 2026). Apple: clear space of a
quarter of the badge's height, at least 40 px tall, artwork unaltered, the black badge
when other stores' badges are shown, the App Store badge first in the row; credit lines go
wherever a site gives legal notices, once. Google: clear space of a quarter of the badge's
height, at least as large as the other badges, artwork unaltered. The page meets these.
Two points are left to Mina: Apple also says "Use one App Store badge per layout", and
the page shows the row twice (under the wall and in the footer); and the site gives no
legal notices, so no credit line is shown.

**The manuscript photograph.** The black-and-white photograph of the page is multiplied
into the parchment with its edges faded, so its paper takes the colour of the ground.

## Responsive behaviour

| Width | Wall | Manuscript page and Synaxis version | Three languages | Screenshots |
|---|---|---|---|---|
| 900 px and up | 6 columns | side by side | side by side | 3 across; presenting 2 across |
| 600 to 899 px | 4 columns | stacked, page first | side by side | 2 across; presenting stacked |
| under 600 px | 3 columns | stacked, page first | stacked per verse | 1 across |

The mockup is drawn for a desktop window only. The narrower layouts in this table are
built and checked with the site itself.

The deck of sources stays one line at every width.

## Assets

Copied from the app repo (`~/Documents/GitHub/synaxis`), which is only read, from this
repo, or from the sources named.

| Asset | Source | Shipped as |
|---|---|---|
| 12 covers | app: `androidApp/.../drawable-nodpi/book_*.webp` | WebP, 427 × 640 |
| Headpiece pieces | app: `androidApp/.../drawable-nodpi/header[1-5]_white.png` | PNG, as is |
| Mark | `logo.png` | WebP at 192 and 384 px; PNG icons at 48 and 180 px |
| Manuscript page | the right-hand page cropped from `img/web/header_source.jpeg` | JPEG, 582 × 970 |
| Structure | `img/web/crowning_sidebar.png`, sidebar only | WebP, 4:5 |
| Variants | `img/web/recon.png` | WebP, 4:5 |
| Tradition | `img/web/vespers_canon.png` | WebP, 4:5 |
| Bible | `img/web/bible_sidebar.png`, sidebar only | WebP, 4:5 |
| Calendar | `img/web/calendar.jpg` | WebP, 4:5 |
| Widget | `img/web/widget.png`, centred on its own background colour | WebP, 4:5 |
| Presenting | `img/web/presentation.png`, `img/web/presenter.png` | WebP, 1040 px wide |
| Footnote | `img/web/footnotes.jpg`, from the top to under the note | WebP, 741 by 604 px |
| Store badges | Apple: developer.apple.com (App Store marketing guidelines). Google: play.google.com (badges page) | Apple's two SVGs and Google's PNG, as downloaded |
| Source cards | image files from Mina, in `sources/` | WebP, 448 px wide, in `img/sources/` |
| Parchment | generated by `_tools/parchment.py` | three JPEGs, about 120 KB together |
| Fonts | app: `sharedUI/.../composeResources/font/` | WOFF2, cut down by `_tools/assets.py`: Latin for Libertine and Cinzel, and for Coptic and Arabic the characters the pages use. 67 KB together |

The covers are plain images at 427 × 640, half the width of the originals. The web app
stores them encrypted; here anyone can save them at that size.

## Texts and facts

| Text | Source |
|---|---|
| Order of the books | `sharedUI/.../home/HomeServices.kt` (the same order as `service/Services.kt`) |
| Titles beside the manuscript page | `Json/psalmody/english-us.json`: `psalms148To150.displayName`, `psalms148To150.psalm148.displayName` |
| Verses beside the manuscript page | `Json/psalmody/{english-us,coptic,arabic}.json`: `psalms148To150.psalm148.content`, items 0 to 2 |
| Sizes of the three languages | `sharedUI/.../text/Fonts.kt`, `BodyFonts.resolve` |
| Space between the language columns | `sharedUI/.../rowviews/TextRowView.kt`, `COLUMN_SPACING` |
| The Arabic separator | `sharedUI/.../text/Colors.kt` (`ARABIC_TRIPLE_DOT`), and its use throughout `Json/psalmody/arabic.json` |
| The ornament at the end of a section | `sharedUI/.../scrolling/SeparatorView.kt` |
| The languages named | the folders of the twelve books in `Json/`; Coptic, which every book has, is not named |
| All English wording | `_docs/copy-sheet.md` |

Each copied text carries an HTML comment naming its source file.

## Wording

All of it comes from `_docs/copy-sheet.md`: 21 pieces of wording, the section titles,
and the six feature titles. Two titles are settled, both Mina's. Until Mina fills it in, the mockup shows the live site's
wording as a stand-in, copied from `index.html` by script, and a marked gap where there
is no wording to use (the opening line, and the sentence under the deck of sources).

## Loading

The redesign also removes the causes of slow first visits found earlier:

- No third-party requests. daisyUI from jsDelivr goes; nothing blocks the first paint
  except the site's own small stylesheet.
- Fonts drop from one 888 KB file to 67 KB across five cut-down files.
- The 266 KB logo is replaced by files under 40 KB.
- Covers in the first view load eagerly with stated dimensions; everything below loads
  lazily.

Target: under 1 MB for the first view, and under 3 MB for the whole home page, the
deck of sources included. As built: 487 KB and 2,155 KB.

The deck's cards are to stay sharp. Each is served 448 px wide, four times its width on
the page, as WebP. The first image, a manuscript leaf, weighs 63 KB at that size (130 KB
at its full 716 px). Twenty cards come to a little over 1 MB. They load lazily and never
hold up the first view.

## Checks before it goes live

`_tools/check.py` runs checks 2 to 5 and 7 and the form's address and field names; all
pass as built. Check 1 was done by eye at the four widths. Check 6 is not done: no message
was sent. Run the script again after any edit to the pages; a new Coptic or Arabic
character also needs `_tools/assets.py <app> fonts` run again.

1. Compare each section with the mockup at 375, 768, 1024 and 1440 px wide.
2. Confirm the page makes no request to another host (the contact form posts to
   Formspree only when sent).
3. Compare every liturgical string with its source file, and every piece of English
   with the copy sheet, by script.
4. Compare the order of the books with `HomeServices.kt` by script.
5. Measure text contrast on the darkest part of the parchment: 7:1 for ink, 4.5:1 for
   muted. As built: 8.4:1 and 4.6:1. The alternate-verse colour, which is the app's own,
   measures 3.3:1 there and is not changed.
6. Send a test message through the contact form.
7. Measure the page weight against the targets above.
8. Confirm that every image in the deck may be published. Two of the twenty
   carry the Vatican Library's own watermark ("© Biblioteca Apostolica Vaticana, all
   rights reserved"): the page with the braided headpiece and bird initial, and the page
   with the braided rule. Mina has permission to publish these two (stated on
   30 December 2026), so they stay. The watermark is left as it is.

## How it lands

Work happens on a branch. The site publishes from `main`, so nothing changes for
visitors until the branch is merged.

## Needed from Mina

None of these blocks the build any more. Each has a default.

| # | Needed | Default if unanswered |
|---|---|---|
| 1 | The copy sheet: titles and wording | The live site's wording stays as a stand-in |
| 2 | The images for the deck of sources | Received: twenty screenshots are in `sources/`, and every card has its image |
| 3 | A sharper image of the BnF Copte 69 page (the crop is 582 px wide) | Use the current crop |
| 4 | The screenshots are the current site's: black theme, and the calendar one shows a home screen without Veneration. Retake them? | Reuse the current ones |
| 5 | (Psalmody in French: no longer arises, since the table of books is gone and the introduction names French once.) | none needed |

## An example footnote in the section on scholarship (decided: the screenshot)

Raised by Mina on 30 December 2026, while going through the copy, and decided the same day
for version B below. The
section may gain an example footnote, perhaps as a screenshot. Mina's reason: the deck's
images are all manuscript pages, which fit the section only loosely (it is scholarship that
assesses such manuscripts), while the introduction speaks of footnotes drawn from scholarly
books and journal articles. The introduction's wording (copy sheet 4) waits for this.

Material at hand: the live site's screenshot of a footnote (`img/web/footnotes.jpg`, on the
hymn Tenen), which this design had dropped, and the footnotes themselves in the app's files.

Two versions were mocked for Mina on 30 December 2026, on a comparison page that exists
only in the local preview (it is not in the repository). Both put the example between
the introduction and the deck.

- **A, set in type.** The app's footnote on Psalm 50 (`Explains.psalm50`), word for word,
  on the parchment: the section's name in Cinzel, the note justified in Libertine with its
  reference mark in rubric, a short rule, and the reference beneath in the muted colour.
  Its italics are slanted by the browser, because the app ships no italic of Libertine.
- **B, the screenshot.** The live site's screenshot, cropped to the note, as a plate with
  rounded corners. On a phone the words inside it come out about 7 px tall.

Mina chose B. As built: `img/shots/footnote.webp`, the live site's screenshot cut from the
top down to the clear band under the two lines of the hymn that show below the note
(741 by 604 px, 52 KB), 520 px wide at most. Its description for screen readers is the
live site's. The comparison page is not kept.

It first stood between the introduction and the deck. Later the same day Mina renamed the
section "The Manuscript Tradition and Scholarship" (it was "Bridging the Gap" when the
paragraphs above were written) and gave it a new order with new wording: introduction,
deck, wording, screenshot. The screenshot now closes the section, under the sentence that
speaks of history, development and meaning.
