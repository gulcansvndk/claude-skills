# Monthly stats refresh — gulcansevindik.com + media kits

Runs on the 3rd of every month (YouTube Analytics lags 2–3 days). Owner pre-approved:
apply the update without asking. Never change prices. Never put prices, a phone number or
a Gmail address in this repo or on the site (contact is hello@gulcansevindik.com).

## 1. Pull numbers (vidIQ, channel UCx7jIJkHr08c8x5RZl8wC8A)
- `vidiq_channel_stats`: subscribers, total videos.
- `vidiq_channel_analytics`: views for the last 12 months (ending at the last full day
  with data); country **watch-time** share and age/gender for the last 90 days.
- Geography buckets: Türkiye · U.S.+Canada · Europe (all European countries except TR) ·
  Azerbaijan and other (rest). Round to whole %, make the four sum to 100.
- Ages: share 35–64, share 25+. Gender: male/female %.

## 2. Rounding rules
| Field | Site (EN / TR) | Media kit page 1 |
|---|---|---|
| Subscribers | floor to 100: `2,400+` / `2.400+` | exact: `2,430` / `2.430` |
| 12-month views | floor to 10K: `530K+` / `530 bin+` | same |
| Videos | floor to 10: `560+` | same |
| Source line | `Source: YouTube Analytics, <Month YYYY>.` / `Kaynak: YouTube Analytics, <Ay YYYY>.` | footer `Data: … <Month YYYY> · Countries and age: last 90 days` / `Veriler: … <Ay YYYY> · Ülke ve yaş: son 90 gün` |

Turkish month names: Ocak Şubat Mart Nisan Mayıs Haziran Temmuz Ağustos Eylül Ekim Kasım Aralık.
Month = the month of the run date. Leave "12 hrs / 12 saat", top-video view counts and press dates alone.

If a number would go DOWN versus what is published (e.g. 12-month views dip), still publish the
true rounded value. If vidIQ fails or data looks broken (zero, >2x jump), change nothing and report.

## 3. WordPress (site gulcansevindik.com, WordPress MCP)
Home pages are one locked block (`templateLock: contentOnly`): section tools don't work,
send the FULL content with `wpcom-mcp-pages-update`.
- EN page id **29**, source `wp/page-29-en.html`; TR page id **8**, source `wp/page-8-tr.html`.
- First `wpcom-mcp-pages-get` with `include_fields:["content","modified"]` and diff against the
  repo copy; if someone edited the live page, start from the live content instead.
- Edit only the stat strings (`<b>…</b>` values, bar `%` texts, source line). Keep literal
  `\u002d\u002d` and `\u0026` escapes in block attributes exactly as they are.
- EN geography bars: widths come from custom CSS (global styles, `wpcom-global-styles-update`
  `css_edits`). Update the four `width:NN%!important` rules under
  `/* Home audience bars */` to match the new percentages.
- Verify with `wpcom-rendered-page-get` (headings intact) and save the new content back to `wp/`.

## 4. Static mirror
Same values in `website/index.html` (stat cards, bars text + inline `width:NN%`, ages,
source line) and `website/tr/index.html`.

## 5. Public media kits (no prices)
- Edit `mediakit/Fiyatsiz-1.dc.html` (TR) and `mediakit/EN-1.dc.html` (EN): subscribers, views,
  videos, the 4 geography bars (label %, `width: NN%`), ages, gender bar, footer date.
  Pages 2 and 3 (`Fiyatsiz-2/3`, `EN-2`, `EN-3-NoPrice`): footer month only.
- Render, check fit (`sh` must be 1056 for every page), assemble — see `assemble.py` header.
- Upload so the URL stays the same:
  `/wp-content/uploads/2026/12/gulcan-sevindik-media-kit-{en,tr}.pdf`
  1. `wpcom-mcp-media-list` search `gulcan-sevindik-media-kit` to get current IDs.
  2. `wpcom-media-upload` (grant), curl the file to the returned upload URL with the bearer token.
  3. Delete the old media item, then `wpcom-media-create` with the same filename
     (`gulcan-sevindik-media-kit-en.pdf` / `-tr.pdf`), upload_ref, sha256.
  4. Confirm the new item's URL equals the old one. If it doesn't, update both home pages'
     "Download media kit" links and `website/assets/` copies.
- Copy the two PDFs to `website/assets/` (replace). Do NOT commit rendered page PDFs/PNGs.
- The PRICED kits are not in this repo; they are not refreshed automatically.

## 6. Commit
Commit everything on the session branch with message
`Monthly stats refresh: <Month YYYY>` and push. Do not open or merge a PR.

## 7. Report (Turkish, short)
Table old → new for each number, what was updated, anything skipped and why.
