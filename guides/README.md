# Printable how-to guides

One A4 page per task, with tick boxes, safety notes and fill-in blanks. Print `pdf/ALL-GUIDES.pdf` for the full set, or a single PDF from `pdf/`. They print from any HP printer via the HP Smart app or your phone's print function.

| # | Guide | Feature tasks |
|---|---|---|
| 01 | [Park the car on ramps safely](01-park-on-ramps.md) ([PDF](pdf/01-park-on-ramps.pdf)) | 005 T001, 004 T021 |
| 02 | [Clear mud and moss from the arches and sills](02-clear-mud-and-moss.md) ([PDF](pdf/02-clear-mud-and-moss.pdf)) | 005 T012-T013 |
| 03 | [Probe an area with a screwdriver](03-probe-with-a-screwdriver.md) ([PDF](pdf/03-probe-with-a-screwdriver.pdf)) | 005 T004-T011 |
| 04 | [Probe the front driver's sill end and arch](04-probe-front-driver-side.md) ([PDF](pdf/04-probe-front-driver-side.pdf)) | 005 T004 |
| 05 | [Probe the rear driver's side and measure the bolt](05-probe-rear-driver-side.md) ([PDF](pdf/05-probe-rear-driver-side.pdf)) | 005 T005-T006, 001 T024-T025 |
| 06 | [Probe the passenger side](06-probe-passenger-side.md) ([PDF](pdf/06-probe-passenger-side.pdf)) | 005 T007-T009 |
| 07 | [Remove the front arch liner and clean behind it](07-remove-front-arch-liner.md) ([PDF](pdf/07-remove-front-arch-liner.pdf)) | 001 T023, 005 T014, T030 |
| 08 | [Find the exhaust leak](08-find-the-exhaust-leak.md) ([PDF](pdf/08-find-the-exhaust-leak.pdf)) | 002 T001-T005 |
| 09 | [Replace an exhaust gasket or flexi](09-replace-an-exhaust-gasket-or-flexi.md) ([PDF](pdf/09-replace-an-exhaust-gasket-or-flexi.pdf)) | 002 T006-T018 |
| 10 | [Treat surface rust and prime](10-treat-surface-rust-and-prime.md) ([PDF](pdf/10-treat-surface-rust-and-prime.pdf)) | 005 T016-T018, 001 T011-T012 |
| 11 | [Spray cavity wax](11-spray-cavity-wax.md) ([PDF](pdf/11-spray-cavity-wax.pdf)) | 005 T019, 001 T017-T018 |
| 12 | [Apply wax-based underbody coating](12-apply-underbody-wax.md) ([PDF](pdf/12-apply-underbody-wax.pdf)) | 005 T020, 001 T019 |
| 13 | [Reseal a cracked seam](13-reseal-a-seam.md) ([PDF](pdf/13-reseal-a-seam.pdf)) | 005 T016-T017, 001 T015 |
| 14 | [Replace a cracked rubber bung](14-replace-a-rubber-bung.md) ([PDF](pdf/14-replace-a-rubber-bung.pdf)) | 005 T015 |
| 15 | [Monthly underside check](15-monthly-underside-check.md) ([PDF](pdf/15-monthly-underside-check.pdf)) | 003 T009-T011 |
| 16 | [Take good photos to send for an opinion](16-photograph-for-claude.md) ([PDF](pdf/16-photograph-for-claude.pdf)) | 003 T016-T019 |

## Notes

- These are general guides, not workshop manual procedures. Product labels and a workshop manual take priority. Guide 09 is a template: its torque value and part numbers are blank on purpose.
- Rebuild the PDFs after editing a guide: `python3 tools/build_guides.py` (needs the `markdown` and `playwright` Python packages, Pillow and Chromium).
- Image paths in the guides are relative to the repo root. Legends on the annotated photos are printed as text under each photo.
