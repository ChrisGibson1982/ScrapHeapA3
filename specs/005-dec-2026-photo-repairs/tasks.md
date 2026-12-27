# Tasks: Repairs and Maintenance from the December 2026 Photos

**Input**: [spec.md](./spec.md), [plan.md](./plan.md)
**Format**: `[ID] [P?] [Story] Description`
Tool list: [`specs/004-tools-needed/tools.md`](../004-tools-needed/tools.md). Photos: `photos/`. Annotated: `images/annotated/2026-12/`.

## Phase 1: Safety and access (any weather)

- [ ] T001 Buy or borrow drive-on ramps and chocks (tools L03, L10). Use ramps instead of a jack on the damaged points
- [ ] T002 Check what the orange jack head in the photos was carrying. If it was taking weight at a split seam, stop using that point
- [ ] T003 Put the creeper, torch and a flat-blade screwdriver together as a probe kit; gloves and glasses on

## Phase 2: Probe every area (US1)

- [ ] T004 [US1] Front driver's sill end and arch: probe the edges around the opening and the pits; record Firm, Soft or Holed with photos
- [ ] T005 [US1] Rear driver's arch lip, box section and rail: probe the split seams and cracks; record
- [ ] T006 [US1] Rear driver's side large bolts: identify them (suspension or subframe mount) and measure the distance from the damage. Under 30cm means MOT prescribed area
- [ ] T007 [US1] Front passenger sill seam and sill end: probe along the whole pinch weld and into the gap by the undertray
- [ ] T008 [US1] Rear passenger rail end, rusty patch and lower-edge slit: probe each
- [ ] T009 [US1] Rear passenger subframe and trailing arm mounts: probe round the bolts and brackets
- [ ] T010 [US1] Peek behind the fibre sill covers and the rear underfloor panel when the car is up; photograph
- [ ] T011 [US1] Log all results in `logs/underside-checks/2026-12.md` and send photos to Claude for marking up

## Phase 3: Stop the water (any weather where possible)

- [ ] T012 [US2] Clear mud, moss and packed dirt from the front driver's arch edge and sill end (annotated photo item 4)
- [ ] T013 [US2] Clear dirt from the gap between the front passenger sill and the plastic undertray
- [ ] T014 [US2] Check the front arch liners; remove and clean behind them (see feature 001, T023)
- [ ] T015 [US2] Replace cracked rubber bungs (front passenger sill; rear driver's body plugs). Confirm part numbers first

## Phase 4: Treat the early areas (dry weather, US2)

- [ ] T016 [US2] Front passenger sill seam: wire-brush loose rust, rust converter, primer, seam sealer on the cracked seam (non-welded work is fine on a sound seam that is not load-bearing; if probing says Soft, go to Phase 5 instead)
- [ ] T017 [US2] Rear passenger rail end and patch: remove peeling underseal, treat, prime, topcoat; reseal the seam
- [ ] T018 [US2] Rear passenger subframe and mounts: clean, treat surface rust, prime
- [ ] T019 [US2] Spray cavity wax into every sill and box section through the drain and access holes, with a flexible lance, on both sides
- [ ] T020 [US2] Apply wax-based underbody coating over the treated areas (not bitumen)
- [ ] T021 [US2] Log products, dates and photos in `logs/maintenance.md`

## Phase 5: Structural areas (US3)

- [ ] T022 [US3] Ask a welder or body shop to look at the car and quote. Ask them to price each area separately, and to confirm structural repairs are continuously seam welded to MOT standard. Cost expectations are in `docs/repair-priorities.md`
- [x] T023 [US3] Removed: the owner will ask the welder to look at the car and quote, so no written request is needed
- [x] T024 [US3] Check MOT history and the next MOT due date on GOV.UK (done 24 Dec 2026; see `docs/mot-history.md`). Next MOT expires 24 Nov 2027, so aim to have the structural areas decided and fixed before then
- [ ] T025 [US3] Decide: full repair, partial repair (worst area first) or another plan, once quotes and the car's value are known
- [ ] T026 [US3] Until then, clear the packed dirt (T012), keep the arch edge clean and wax what you can reach

## Phase 6: Exhaust (see feature 002)

- [ ] T027 Inspect the crack along the rear silencer's top seam; check for black staining at the crack and the joints (see `specs/002-exhaust-blow/tasks.md`)

## Phase 7: Recheck

- [ ] T028 Re-photograph each treated area after a month and compare to the December photos
- [ ] T029 Add every area to the monthly check (feature 003) and rate it each month

## Phase 8: Replacements for tasks that no longer fit (added 27 Dec 2026)

Feature 001 was written before the December photos. These tasks replace the parts of it that do not suit the driver's side damage.

- [ ] T030 [US1] Plan how to see behind the front driver's arch liner (replaces 001 T005, which assumed stands with the wheel off). Options: ramps with the steering on full lock to reach the liner fixings from the wheel arch, or leave it for the welder to see on their lift (tell them first, 001 T028). Do not lift on the driver's side sill points
- [ ] T031 [US2] For each area that probes Firm and is non-structural, choose between wax only or a protective patch. A patch uses 001 T010-T016
- [ ] T032 [US3] For each structural area that probes Soft or Holed, do not repair it with adhesive, rivets, filler or brazing (MOT manual). Hold it for the welder (T022) and keep it clean and protected meanwhile (T012, T026)
- [ ] T033 [US3] After the driver's side is repaired, confirm the sill and jack points are sound, then update the lifting guide and diagram and remove the do-not-load markers (`tools/draw_lift_points_diagram.py`, `BLOCKED`)

## Notes
- More tasks will be added by the owner later.
- Stop and re-assess if probing shows more damage than the photos suggest.
