# Feature Specification: Monthly Underside Check

**Feature Branch**: `003-monthly-underside-check`
**Created**: 2026-12-20
**Status**: Draft
**Vehicle**: 2006 Audi A3 Sportback (5-door) 2.0 TFSI (BWA), 6-speed DSG, RHD, believed 8P (8PA), UK road car (see [reference](../../docs/reference.md))

## Summary

A repeatable monthly inspection of the whole underside, covering all sides of the car, so that rust is caught early, tracked over time, and handled with cheap DIY fixes before it needs paid welding. Supports the project goal: keep the car on the road for the next 3-5 years. The owner cannot weld, so early detection is the main defence.

Each month the owner takes a standard set of photos and records a condition rating per area. Photos can be shared with Claude for an opinion; Claude compares them with earlier months and recommends actions.

## User Scenarios & Testing

### User Story 1 - Establish a baseline (Priority: P1)

As the owner, I want a full set of baseline photos and ratings now, in wet weather, so future checks have something to compare against.

**Why this priority**: Without a baseline, change over time cannot be judged.

**Independent Test**: A baseline log exists with every area rated and at least one photo per area.

**Acceptance Scenarios**:
1. **Given** the car is safely supported, **When** every area in the checklist is photographed and rated, **Then** a baseline file exists in `logs/underside-checks/`.
2. **Given** an area is hard to see, **When** it cannot be photographed, **Then** it is marked "not seen" and flagged for a better look later.

---

### User Story 2 - Monthly check and comparison (Priority: P2)

As the owner, I want to repeat the same check each month and see what has changed.

**Independent Test**: A new dated log exists each month, and every area shows whether it is the same, worse, or better than last month.

**Acceptance Scenarios**:
1. **Given** last month's log, **When** this month's photos and ratings are recorded, **Then** changes are noted per area.
2. **Given** an area has worsened, **When** it is logged, **Then** a repair task is raised under the relevant feature.

---

### User Story 3 - Get an opinion on photos (Priority: P3)

As the owner, I want to send photos to Claude with area labels and get a second opinion on severity and the cheapest sensible fix.

**Independent Test**: Each photo set sent is labelled by area and month, and the reply is recorded in the log.

---

### User Story 4 - Escalation rules (Priority: P4)

As the owner, I want clear triggers for when something moves from monitor to DIY repair to paid welding, so I do not over- or under-react.

**Independent Test**: The escalation table in this spec is applied in each monthly log.

---

### Edge Cases
- Weather is wet: do the check anyway if safe, but delay any repair work until dry.
- Dirt, mud or underseal hides the metal: note it and plan a clean, rather than guessing.
- New rust appears near structural areas (subframe mounts, seatbelt mounts, suspension mounts, jacking points): escalate immediately.
- Brake or fuel lines are corroded: treat as safety-critical, not just MOT.

## Requirements

### Functional Requirements
- **FR-001**: The check MUST be done once a month, with a dated log in `logs/underside-checks/YYYY-MM.md`.
- **FR-002**: The check MUST cover all sides: driver's side, passenger side, front, rear, and the centre of the floor.
- **FR-003**: Each area MUST be rated: Sound, Surface rust, Bubbling or flaking, or Perforated; or "Not seen".
- **FR-004**: Photos MUST be named `YYYY-MM_area_angle.jpg` and stored in `photos/`.
- **FR-005**: Each log MUST note changes compared with the previous month.
- **FR-006**: Any area rated Bubbling or flaking, or Perforated, MUST result in a task under a feature.
- **FR-007**: Safety rules apply: axle stands on level ground, never just a jack; eye protection when poking at rust.
- **FR-008**: Photos sent to Claude for opinion SHOULD be labelled with area and month.
- **FR-009**: Photos committed to the repo MUST have location metadata removed first (the repo is public); marked-up copies go in `images/annotated/YYYY-MM/` and originals in `photos/` are never edited.
- **FR-010**: Marked-up photos SHOULD use the standard colours (red damage, amber check closer, green drain or access hole, blue wax access point) with a numbered legend.

### Visual Guide

The numbers below match this overview diagram (view from above, front at the top; right-hand-drive, so the driver's side is on the right):

![Underside overview with the 13 checklist areas numbered](../../images/reference/underside-overview.png)

Marked-up photos of the real car are stored in `images/annotated/`. Example: [driver's side arch hole, December 2026](../../images/annotated/2026-12/2026-12_driver-arch_hole_closeup_annotated.jpg). How the annotating works is explained in [docs/annotating-photos.md](../../docs/annotating-photos.md).

### Areas to Check
1. Driver's side sill and seam
2. Passenger side sill and seam
3. Front driver's side arch
4. Rear driver's side arch
5. Front passenger side arch
6. Rear passenger side arch
7. Front subframe and mounting points
8. Rear subframe or axle mounting points
9. Floor pan, front to back
10. Jacking points
11. Brake lines and fuel lines
12. Exhaust, including the flexi and joints (links to feature 002)
13. Previous repairs (patches, sealer, wax coverage)

The known hole is on the driver's side arch (area 3 or 4); the owner is to confirm whether it is the front or rear arch.

### Escalation Guide

| Rating | Meaning | Action |
|--------|---------|--------|
| Sound | Paint, underseal or metal intact | Monitor |
| Surface rust | Orange dusting or light scale | Clean, treat and wax when dry |
| Bubbling or flaking | Rust under paint or underseal | DIY repair task when dry |
| Perforated | Holes through the metal | DIY patch and seal; if structural, last-resort paid welding |
| Structural or safety-critical | Mounts, seatbelt points, brake or fuel lines | Prioritise immediately; get advice and consider welding |

### Key Entities
- **Check Log**: a monthly file with ratings, photos and changes.
- **Area Rating**: condition of one area for one month.
- **Photo Set**: labelled images for an area and month.

## Success Criteria
- **SC-001**: A log exists for every month of the 3-5 year period.
- **SC-002**: No area gets worse for more than one month without a task being raised.
- **SC-003**: Rust is caught early enough that paid welding is avoided, or at least planned well ahead.
- **SC-004**: The car passes MOTs for 3-5 years with no surprise corrosion failures.

## Assumptions and Auto-Answered Questions (for owner review)

| # | Question | Assumed answer |
|---|----------|----------------|
| 1 | How often? | Monthly, around the same date each month. |
| 2 | Start when? | Now, as a baseline, even though the weather is wet. |
| 3 | Do repairs happen during the check? | No, checks only observe, photograph and rate; repairs follow when dry. |
| 4 | Where are photos kept? | `photos/` in this repo, plus labelled photos sent to Claude when an opinion is wanted. |
| 5 | Is a lift needed? | No; axle stands on level ground, a torch and a phone camera are enough. |
| 6 | Reminders? | Not set up yet; a recurring calendar reminder could be added later. |

## Reference Links

Full list in [docs/reference.md](../../docs/reference.md). The most useful for this feature:

- [Video: Buying advice, Audi A3 (8P) 2003-2012, common issues and inspection](https://www.youtube.com/watch?v=eH8Pu-gSHZM)
- [Video: Audi A3 8P common problems, buyers guide](https://www.youtube.com/watch?v=rf-O1VYF1z0)
- [Video: Under carriage quick inspection, how to spot problems](https://www.youtube.com/watch?v=uHughZ0XKIA)
- [Video (short): suspension rust warning for VW group cars including the A3](https://www.youtube.com/watch?v=G2pNwpwqMps)
- [Autodoc: Audi A3 jacking points](https://www.autodoc.co.uk/info/audi-a3-jacking-points)
- [AudiWorld: Audi A3, how to jack up your car](https://www.audiworld.com/how-tos/a/audi-a3-how-to-jack-up-your-car-421220)
- [MOT manual, Section 6: body, structure and attachments](https://gov.uk/guidance/mot-inspection-manual-for-private-passenger-and-light-commercial-vehicles/6-body-structure-and-attachments)
- [Images: Audi A3 8P underside](https://www.google.com/search?tbm=isch&q=Audi+A3+8P+underside)
- [Images: Audi A3 8P subframe](https://www.google.com/search?tbm=isch&q=Audi+A3+8P+subframe)
- [Videos: Audi A3 8P underside inspection](https://www.youtube.com/results?search_query=Audi+A3+8P+underside+inspection)
