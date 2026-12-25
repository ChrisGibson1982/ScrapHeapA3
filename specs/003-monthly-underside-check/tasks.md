# Tasks: Monthly Underside Check

**Input**: [spec.md](./spec.md), [plan.md](./plan.md)
**Format**: `[ID] [P?] [Story] Description`

## Phase 1: Setup

- [ ] T001 Create `logs/underside-checks/TEMPLATE.md` (done in the initial commit; adjust as needed)
- [ ] T002 [P] Agree the photo naming convention `YYYY-MM_area_angle.jpg` and create the `photos/` folder
- [ ] T003 [P] Decide a fixed day each month for the check and set a recurring reminder

## Phase 2: Baseline, December 2026 (US1)

- [ ] T004 [US1] Support the car safely on level ground (drive-on ramps and chocks for now; see `docs/lifting-and-support.md` before using stands on any driver's side point)
- [ ] T005 [US1] Photograph and rate each area in the checklist, driver's side first, then rear, passenger side and front, then the centre floor
- [ ] T006 [US1] Mark any area that could not be seen as "Not seen" and note what is needed to see it
- [ ] T007 [US1] Save the baseline as `logs/underside-checks/2026-12.md`
- [ ] T008 [US1] Send the baseline photos to Claude, labelled by area, for an opinion; record the reply in the log

## Phase 3: Monthly routine (US2, US3)

- [ ] T009 [US2] January 2027 check: repeat the photos and ratings, note changes since December
- [ ] T010 [US2] February 2027 check
- [ ] T011 [US2] March 2027 check, and review whether the weather is dry enough to start repair tasks (feature 001)
- [ ] T012 [US3] For any area that has changed, send labelled photos to Claude for a severity opinion and cheapest sensible fix
- [ ] T013 [US2] For any area rated Bubbling or flaking, or Perforated, raise a repair task under the relevant feature

## Phase 4: Review (US4)

- [ ] T014 [US4] Each December: write a yearly summary of trends and MOT readiness in `logs/underside-checks/summary-YYYY.md`
- [ ] T015 [US4] Before each MOT: do an extra check of structural areas and previous repairs

## Phase 5: Annotated photos (supports US1 to US3)

- [ ] T016 Photograph each of the 13 areas: one wide shot showing where it is on the car and one close-up, using a torch
- [ ] T017 Remove location metadata from each photo with `tools/strip_exif.py` (the repo is public) and save it in `photos/` using the naming convention
- [ ] T018 Send the photos to Claude with the area number; Claude saves marked-up copies in `images/annotated/YYYY-MM/` (circling drain holes, seams and suspect spots)
- [ ] T019 Link the annotated images in that month's log
- [x] T020 Confirm whether the known hole is on the front (area 3) or rear (area 4) driver's side arch. Confirmed: front driver's side arch (area 3); December photo files relabelled
- [ ] T021 Take close-ups of each sill drain hole and the exhaust flexi and joints for the annotated set (supports feature 002)
- [ ] T022 Take photos of the front and rear underside with the car on drive-on ramps so the real jack and stand points can be marked (see `docs/lifting-and-support.md`)
- [ ] T023 Take passenger side photos of the same areas for comparison (sills, arches, sill ends)

## Notes
- More tasks will be added by the owner later.
- Repairs are not done during the check; they follow in a dry spell.
