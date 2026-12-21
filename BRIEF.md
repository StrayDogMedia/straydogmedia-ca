# Stray Dog Media — Content & Redesign Brief

Working document for the site build. Positioning was **repositioned** (2026-07-29)
from a general "video / photo / web design" agency to a focused **video & livestream
studio for the Haut-Saint-Laurent**, built as the **twin of strAI.ca**.

---

## 1. Positioning (current)

**Repositioned again 2026-07-31 (v0.4).** From "video & livestream studio for hire" to
**the video record of the Haut-Saint-Laurent** — an ongoing, publicly free archive of
community life, with the YouTube channel as the product and commercial work downstream.

- **What:** the authoritative video record of community life in the Haut-Saint-Laurent.
- **Why the change:** much of Stray's work is pro-bono. Framing the site as a services
  brochure undersold the real asset — the archive — and made "hire us" the only way in.
- **The ask changed:** primary CTA is now *invite us to your event*, not *talk about
  your project*. Municipalities and organizers should feel they can ask before they
  worry about budget. Pricing and packages live on `services.html` only.
- **Channel:** `@StrayDogMedia_ca` · channel_id `UCiURtAT2FjCeqf2WbwkcJSA`.
- **For:** event organizers · municipalities · OBNL · clubs · local businesses.
- **Tagline:** Capture. Create. Connect. / "Live and unleashed." (channel voice).
- **Twin:** strAI.ca — same team/region, cross-linked both ways.
- **Bilingual:** FR default, EN toggle. Every string needs a `data-fr`/`data-en` pair.
- **Contact on file:** straydogmedia.ca@gmail.com · 514-618-6185.

### YouTube integration (how it stays current)

YouTube's channel RSS feed sends **no CORS header**, so the browser cannot read it.
`.github/workflows/youtube-latest.yml` runs daily (and on demand), fetches the feed
server-side via `.github/scripts/fetch_youtube.py`, and commits
`assets/data/latest-videos.json`. The page reads that file same-origin. No API key,
no third-party service. If the fetch fails the script exits without writing, so a
stale list can never be replaced by an empty one.

## 2. Content still to finalize ⚠️

The current live site is a no-code SPA whose copy couldn't be auto-scraped. New copy
was **written fresh** for the reposition; confirm/adjust the following:

- [ ] Approve the new French + English copy on all pages (Stray's voice check).
- [ ] **Portfolio (`work.html`):** real projects — embedded YouTube/Vimeo, thumbnails, titles, client, category.
- [ ] Any **pricing / packages** to publish, or keep quote-only?
- [ ] Confirm **service list** (add drone? photography as its own line? podcast/multicam studio?).
- [ ] **Testimonials / client logos** (municipalities, businesses, OBNL).
- [ ] Confirm **coverage area** wording ("Haut-Saint-Laurent" + which nearby areas).
- [ ] High-res **logo source** (SVG/AI) + brand photo/video library for hero + cards.
- [ ] Dedicated email? (e.g. `hello@straydogmedia.ca`) vs the current gmail.

## 3. Contact method — recommendation ✅

**Recommended: a Formspree "project inquiry" form** (implemented on `contact.html`),
plus direct phone + email. Why:

- **Twin-consistent** — strAI.ca already uses Formspree; same no-backend, spam-filtered pattern.
- **Qualifies leads** — captures org type, service, and **event date** (critical for livestream
  scheduling) so you can quote fast without a back-and-forth.
- **Low friction / free tier**, works on static GitHub Pages, AJAX success state built in.

**Done:** SDM Formspree form wired in `contact.html` (`f/xqerjgop`, its own project,
submissions → straydogmedia.ca@gmail.com). Separate from strAI's `mjgpqgkz`.
*Note: Formspree's free tier is 50 submissions/mo — upgrade if volume grows.*

*Optional add-on:* a "book a discovery call" link (Calendly/Google Appointments) next to the
form for higher-intent municipal/business leads. Say the word and I'll wire it in.

## 4. Design decisions

**v0.5 — "light fade" (2026-12-20).** Restyled to match the thumbnails, reels and livestream
graphics, and the SDM Design System. Visual change only: copy, page structure, the bilingual
toggle and the YouTube feed are untouched. See `design-system.html` for the living guide.

- Palette: Charcoal `#191919` (ground, dark stays the default theme), Blush `#F8D5D0`
  (the pink of STRAY DOG; kickers, links, focus rings, accents; 13:1 on charcoal),
  Paper `#FFFFFF` (headlines and body on charcoal). True-grey neutral ramp between them.
- Fade: `rgba(25,25,25,0.85)` over footage and video — charcoal, never pure black. The
  bottom fade eases in from about halfway down (`--grad-fade`).
- Red `#FF0000` is for banners, channel art and intros only. It is **off the site**; the one
  exception is the YouTube subscribe button (`.btn-yt`), which stays YouTube red.
- Type: **Open Sans only** (300 / 400 / 700 / 800). Headlines are Bold in sentence or title
  case, never uppercase. Kickers are Bold, uppercase, 0.02em, blush. Leads and second lines
  are Light. Mono is gone.
- Shape: photos, video, cards and panels are square and run edge to edge (radius 0);
  buttons, chips and inputs are 8px. No glows, no film grain, no vignette.
- Light theme: blush fails contrast on white (1.4:1), so it is never text there. Kickers and
  links are charcoal; blush appears only as a fill with charcoal text, or as a rule/underline.
  `.stage` (hero) and `.band-cta` keep the charcoal ground in both themes.
- Logo: the SDM lockup (camera-and-paw icon + STRAY DOG MEDIA) in the nav and footer, two
  exports in `assets/brand/` (white/blush for dark, charcoal "ink" for light). Cut from the
  "Live and Unleashed — Logo band" thumbnail; replace with the master vector when it exists.
- Mascot: per the design system, Stray is for banners, intros and outros — removed from the
  hero. `assets/brand/mascot-dog.png` stays in the repo.
- Signature moves: `.slab` (phrase on a blush block) · `.spec-row` (four-up capability strip)
  · `.band-cta` (the closing CTA band, was `.band-red`) · `.stage` (forces charcoal).
- Sibling of strAI: shared class conventions, bilingual + theme toggles, GSAP reveals, cross-links.
- Hosting target: static GitHub Pages, custom domain via `CNAME`.

Superseded: v0.3 "refined but dangerous" (film black, blood red, three-family type stack,
grain + vignette, mascot hero).

**Blocked on assets** (site codes around them gracefully in the meantime):

- [ ] Master vector (SVG/AI) of the lockup — the current PNGs are cut from a 1280×720 thumbnail.
- [ ] `og:image` — the YouTube banner art, cropped 1200×630, for link previews.
- [ ] **Real figures for the `.stat-strip`** — events documented, hours streamed, years
      active, communities covered. The component is built and demoed in
      `design-system.html`, but it is **commented out of `index.html`** so no invented
      number ships. One message from Stray puts it live.
- [ ] Confirm the archive categories and whether YouTube playlists exist to link each to.

## 5. Next steps

1. Stray reviews all pages + copy → approve / adjust.
2. Create Formspree endpoint; add portfolio content.
3. Create GitHub remote + enable Pages.
4. DNS cutover off the current builder to GitHub Pages.
