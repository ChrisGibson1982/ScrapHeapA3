# Feature Specification: Underside Rust

**Feature Branch**: `001-underside-rust`
**Created**: 2026-12-20
**Status**: Draft
**Vehicle**: 2006 Audi A3 Sportback (5-door) 2.0 TFSI (BWA), 6-speed DSG, RHD, believed 8P (8PA), UK road car (see [reference](../../docs/reference.md))

## Summary

A hole has rotted through low on the front driver's side wheel arch / sill seam, with lifted underseal and seam sealer around it. Rust appears to be travelling along the seam and possibly inside the sill. The owner cannot weld, and paying for welding is a last resort. The goal is to stop the corrosion spreading and keep the car passing MOTs for the next 3-5 years using DIY-grade repairs and protection. Bodywork waits for dry weather; inspection and photo assessment start now (see feature 003).

## User Scenarios & Testing

### User Story 1 - Seal and protect the driver's side arch hole (Priority: P1)

As the owner, I want the hole cleaned back, treated, patched and sealed so that water and salt stop getting in and the rust stops spreading.

**Why this priority**: It is the known, visible defect and the most likely near-term MOT risk.

**Independent Test**: After repair, no bare metal or open holes are visible in the area; seams are sealed; cavity wax is present inside the sill; the area survives a winter without new bubbling or weeping rust.

**Acceptance Scenarios**:
1. **Given** the area is dry and cleaned, **When** all loose rust and underseal is removed, **Then** only sound metal remains around the hole (screwdriver test passes).
2. **Given** a treated, primed edge, **When** a steel patch is bonded and mechanically fixed, **Then** the hole is fully covered and the patch is rigid.
3. **Given** the patch is in place, **When** seam sealer, paint and wax-based underbody coating are applied, **Then** no bare metal is exposed.

---

### User Story 2 - Assess the full extent of underside corrosion (Priority: P2)

As the owner, I want a full underside inspection so I know whether the rust is local or widespread and can plan work accordingly.

**Why this priority**: The scope of the whole project depends on what else is found.

**Independent Test**: A written and photographed inspection log exists covering sills, both arches, subframe mounts, floor pan, jacking points, brake and fuel lines.

**Acceptance Scenarios**:
1. **Given** the car is safely on axle stands, **When** the underside is checked panel by panel, **Then** each area is logged as sound, surface rust, or perforated.
2. **Given** soft or holey metal is found elsewhere, **When** it is logged, **Then** a follow-up task is raised and a welding quote is considered.

---

### User Story 3 - Cavity and underbody protection (Priority: P3)

As the owner, I want cavity wax and underbody coating applied to sills and vulnerable areas so rust does not start elsewhere.

**Independent Test**: Wax is visible through drain holes and access points of both sills; exposed underbody areas have a wax-based coating.

---

### User Story 4 - Yearly maintenance routine (Priority: P4)

As the owner, I want a simple annual routine so protection does not degrade unnoticed over 3-5 years.

**Independent Test**: A dated maintenance log shows a post-winter wash, inspection and wax top-up each year.

---

### Edge Cases
- Rust found to be extensive once cleaned back: stop DIY patching in that area and get a welding quote.
- Weather turns wet or cold mid-repair: pause, cover, and resume in a dry window.
- Tester refuses a non-welded patch at MOT: pay for a welded repair as a last resort; keep photos and records.
- Rust reaches structural mounts (subframe, seatbelt, suspension): treat as MOT-critical, prioritise welding.

## Requirements

### Functional Requirements
- **FR-001**: All loose rust, flaking paint and failed underseal around the hole MUST be removed back to sound metal.
- **FR-002**: Cleaned metal MUST be treated with a rust converter or phosphoric-acid treatment and primed with a zinc-rich or epoxy primer.
- **FR-003**: The hole MUST be covered with a steel patch bonded with panel adhesive and fixed mechanically (rivets or self-tapping screws).
- **FR-004**: Seams MUST be sealed with seam sealer and the repair topcoated.
- **FR-005**: Cavity wax MUST be applied inside the affected sill via drain/access holes.
- **FR-006**: A wax-based underbody coating SHOULD be applied to exposed underside areas in preference to bitumen underseal.
- **FR-007**: A full underside inspection MUST be recorded with photos.
- **FR-008**: Repair actions MUST be logged with date, products and photos.
- **FR-009**: Expanding foam, body filler and fibreglass MUST NOT be used as the structural fix.

### Key Entities
- **Rust Area**: a location on the underside (e.g. driver's side rear arch / sill seam) with condition (sound, surface rust, perforated), photos, and linked tasks.
- **Repair Task**: a unit of work with materials, weather requirements and status.
- **Maintenance Log Entry**: date, area, action, products, notes.

## Success Criteria
- **SC-001**: The car passes its next MOT with no corrosion advisory or failure for this area.
- **SC-002**: No visible new rust bleed or bubbling around the repair after one full winter.
- **SC-003**: The area stays MOT-acceptable for 3-5 years, or a welded repair is scheduled before it is not.
- **SC-004**: The whole underside is inspected and recorded within the first dry spell.

## Assumptions and Auto-Answered Questions (for owner review)

The following were answered using best judgement and should be reviewed:

| # | Question | Assumed answer |
|---|----------|----------------|
| 1 | Is welding in scope? | No. The owner cannot weld and would have to pay, so it is a last resort, used only if inspection shows structural rust or the MOT fails and DIY options are exhausted. |
| 2 | Time horizon? | 3-5 years of continued road use. |
| 3 | Who does the work? | Owner, DIY, on a driveway with axle stands. |
| 4 | Budget? | Low: materials in the tens-of-pounds to low-hundreds range per task; paid welding only as a last resort. |
| 5 | When? | Inspection and photo assessment start now; repair waits for a dry spell because it is currently wet. |
| 6 | Is the car a daily driver? | Assumed it needs to stay road legal; downtime should be short. |
| 7 | Scope beyond the driver's side arch? | Yes, a full underside inspection is included; further repair stories are added later by the owner. |
| 8 | MOT strictness? | Assume a tester may fail non-welded repairs near structural areas. |
| 9 | Documentation? | Photo log plus a markdown maintenance log in this repo. |
| 10 | Vehicle? | 2006 A3 Sportback (5-door) 2.0 TFSI (BWA), RHD, 6-speed DSG, believed 8P (8PA); confirm via the VIN (7th and 8th characters `8P`). |
| 11 | Which arch is the hole on? | The front driver's side arch (area 3 on the checklist), confirmed by the owner. See the annotated photo in [docs/annotating-photos.md](../../docs/annotating-photos.md). |

## Update 24 Dec 2026: damage is wider and looks structural

Photos of the driver's side front and rear (annotated in `images/annotated/2026-12/`) show more than a hole in the arch:
- **Front:** a large opening with daylight showing at the sill end, pits and holes through the underseal, and a delaminating sill seam at the jacking point area.
- **Rear:** split and delaminating seams, a cracked box section and flaking metal next to a large bolt.

The MOT manual (gov.uk, Appendix A) fails corrosion in the prescribed area (load-bearing structure within 30cm of a mounting) if it has caused a hole, does not feel firm, or gives way under a finger, thumb or tool. It also says adhesive bonding, fibre reinforcement, body filler, brazing and soldering are **not acceptable repairs on load-bearing members**, and that patches must be continuously seam welded. Adhesive and rivet patches (FR-003) are only suitable for non-structural skin panels. My earlier chat advice that they were a durable route for this kind of damage was wrong.

Consequence: the 3-5 year goal without welding is unlikely for these areas. A screwdriver probe will decide how bad each one is, and a welding quote is now part of the plan (Phase 6 in `tasks.md`). Cavity wax, clearing mud and moss, and keeping water out still help slow things down in the meantime.

## Reference Links

Full list in [docs/reference.md](../../docs/reference.md). The most useful for this feature:

- [MOT manual, Appendix A: structural integrity and corrosion](https://www.gov.uk/guidance/mot-inspection-manual-for-private-passenger-and-light-commercial-vehicles/appendix-a-structural-integrity-and-corrosion)
- [Video: How to repair a rusted wheel arch](https://www.youtube.com/watch?v=zFXXC48YJ-8)
- [Video: Glue-on wheel arch rust repair panels with panel adhesive](https://www.youtube.com/watch?v=l3RztfKsrUw)
- [Video: How to do a rust repair on a wheel arch / rear quarter](https://www.youtube.com/watch?v=A_HVf6tpRLw)
- [Video: Cavity wax, rust proofing the sills from the inside](https://www.youtube.com/watch?v=MXDz5SiFuOc)
- [Video: Front wheel arch liner replacement and mud/rust trap, 2010 A3 8P Sportback](https://www.youtube.com/watch?v=-XBRG2U_Y90)
- [Sill repair panel, A3 8P (shows the sill shape)](https://easyparts.online/sill-repair-panel-for-audi-a3-8p-2003-2012-left-right-symmetrical-9036)
- [Images: Audi A3 8P rear wheel arch rust](https://www.google.com/search?tbm=isch&q=Audi+A3+8P+rear+wheel+arch+rust)
- [Images: Audi A3 8P sill](https://www.google.com/search?tbm=isch&q=Audi+A3+8P+sill+rust)
