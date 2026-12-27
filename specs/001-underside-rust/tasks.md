# Tasks: Underside Rust

**Input**: [spec.md](./spec.md), [plan.md](./plan.md)
**Format**: `[ID] [P?] [Story] Description` where `[P]` means it can be done in parallel.

## Phase 1: Preparation

- [ ] T001 Pick a dry, ideally 10C+ weather window for the repair; note it in `logs/maintenance.md`
- [ ] T002 Buy PPE and tools: axle stands, wire cup brush / flap discs, rivet gun or self-tapping screws, caulking gun, cavity wax spray kit with flexible lance. The full list, with what is already owned, is in feature 004 (`specs/004-tools-needed/tools.md`)
- [ ] T003 [P] Buy materials: rust converter, zinc-rich or epoxy primer, sheet steel or repair panel, panel adhesive, seam sealer, topcoat
- [ ] T004 [P] Buy protection products: cavity wax and wax-based underbody coating (not bitumen underseal)
- [ ] T005 Raise the car safely on axle stands with the wheel off the driver's side. **Superseded 25 Dec 2026:** the December photos show damage beside the driver's side sill points, so use ramps and chocks and do not load those points; see `docs/lifting-and-support.md`

## Phase 2: Inspection (US2)

- [ ] T006 [US2] Take close-up before photos of the driver's side arch hole and surrounding area from several angles
- [ ] T007 [US2] Screwdriver-test around the hole, sill edge and jacking point for soft or holey metal; record findings
- [ ] T008 [US2] Inspect the rest of the underside: both sills, all four arches, subframe mounts, floor pan, brake and fuel lines; log each area as sound / surface rust / perforated in `logs/inspection.md`
- [ ] T009 [US2] If structural areas are affected, note it in `logs/inspection.md` and get a local welding quote as a last resort (the owner cannot weld; DIY options come first)
- [ ] T023 [US2] Check whether the front driver's side wheel arch liner can be removed to see behind it and clear out trapped mud, which holds moisture against the arch and sill end (see the 8P arch liner video in `docs/reference.md`)

## Phase 3: Repair the front driver's side arch hole (US1)

> Blocked until the weather is dry (see T001). It is wet at the moment, so inspection (Phase 2) and the monthly checks in feature 003 come first.

- [ ] T010 [US1] Remove loose underseal, flaking paint and rust around the hole back to sound metal **Only on areas that probe Firm and are non-structural. Structural areas follow feature 005 Phase 5 and 8.**
- [ ] T011 [US1] Apply rust converter to remaining surface rust and leave to cure per product instructions **Only on areas that probe Firm and are non-structural. Structural areas follow feature 005 Phase 5 and 8.**
- [ ] T012 [US1] Prime cleaned metal with zinc-rich or epoxy primer **Only on areas that probe Firm and are non-structural. Structural areas follow feature 005 Phase 5 and 8.**
- [ ] T013 [US1] Cut and shape a steel patch (or fit a repair panel) to overlap the hole onto sound metal **Only on areas that probe Firm and are non-structural. Structural areas follow feature 005 Phase 5 and 8.**
- [ ] T014 [US1] Bond the patch with panel adhesive and fix with rivets or self-tapping screws. **Non-structural panels only** (for example the outer arch skin well away from any mounting point). Do not use on sills, box sections or anywhere within 30cm of a mounting; see T024-T029.
- [ ] T015 [US1] Seal patch edges and seams with seam sealer **Only on areas that probe Firm and are non-structural. Structural areas follow feature 005 Phase 5 and 8.**
- [ ] T016 [US1] Topcoat the repair and take after photos **Only on areas that probe Firm and are non-structural. Structural areas follow feature 005 Phase 5 and 8.**

## Phase 4: Protection (US3)

- [ ] T017 [US3] Apply cavity wax inside the driver's side sill via drain and access holes
- [ ] T018 [P] [US3] Apply cavity wax inside the passenger side sill
- [ ] T019 [US3] Apply wax-based underbody coating over the repair and other exposed, cleaned areas
- [ ] T020 [US3] Record products used, dates and photos in `logs/maintenance.md`

## Phase 5: Maintenance (US4)

- [ ] T021 [US4] After each winter: wash out arches and sills, inspect the repair, and top up cavity wax
- [ ] T022 [US4] Review MOT advisories and decide whether a welded repair should be scheduled

## Phase 6: Structural damage found 24 Dec 2026 (see spec update)

- [ ] T024 [US2] Probe the rear driver's side seams, box section and arch lip with a screwdriver and a torch. Photograph what goes soft or gives way. Annotated photos: `images/annotated/2026-12/`
- [ ] T025 [US2] Identify the large bolts next to the rear damage (suspension or subframe mounting?) and measure how far the damage is from each. Anything within 30cm is in the MOT "prescribed area"
- [x] T026 [US2] Check the MOT history and next MOT due date on GOV.UK, and look for earlier corrosion advisories on the sill, subframe or arch
- [ ] T027 [US2] Ask a welder or body shop to look at the car and quote, priced per area: (a) front driver's sill end and arch, (b) rear driver's box section and arch. See `docs/repair-priorities.md` for rough ranges
- [ ] T028 [US2] Before any garage puts the car on a lift, tell them about the rust at the driver's side sill points
- [ ] T029 [US2] Decide between full repair, partial repair (worst area only) or another plan, once you have the quotes and know what the car is worth

## Notes
- More tasks will be added by the owner later.
- Keep before/during/after photos in `photos/`.
- Pause repair tasks if the weather turns wet or cold.
