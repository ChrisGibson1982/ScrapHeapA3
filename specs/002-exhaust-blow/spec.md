# Feature Specification: Exhaust Blow

**Feature Branch**: `002-exhaust-blow`
**Created**: 2026-12-20
**Status**: Draft
**Vehicle**: 2006 Audi A3 Sportback (5-door) 2.0 TFSI (BWA), 6-speed DSG, RHD, believed 8P (8PA), UK road car (see [reference](../../docs/reference.md))

## Summary

The exhaust is blowing (leaking exhaust gas) somewhere in the system. Advice received from someone familiar with these cars is that the usual causes are:

1. The flexi (flexible section of the exhaust) has failed from age or from being disturbed.
2. Old gaskets were reused when the exhaust was last worked on.
3. Joints were not tightened properly.

The MOT history backs up the flexi theory: the Nov 2025 and Nov 2026 MOTs both carried an advisory for a minor exhaust gas leak at the front exhaust flexi pipe (6.1.2 (a)). See [`docs/mot-history.md`](../../docs/mot-history.md).

A practical tip from the owner's brother (a mechanic): look for black staining to find where it is blowing.

The goal is to locate the leak, fix it with the correct parts, and confirm it no longer blows or fails the MOT.

## User Scenarios & Testing

### User Story 1 - Locate the exhaust leak (Priority: P1)

As the owner, I want to find exactly where the exhaust is blowing so I only replace what is actually faulty.

**Why this priority**: The fix depends entirely on where the leak is.

**Independent Test**: The leak location is identified and documented with photos (soot marks, audible leak point, or flexi damage).

**Acceptance Scenarios**:
1. **Given** a cold engine, **When** the engine is started and the system checked for sound and soot marks, **Then** the leak is traced to a specific joint, gasket or the flexi.
2. **Given** the car is safely raised, **When** the flexi and joints are inspected, **Then** each is logged as OK, loose, or failed.

---

### User Story 2 - Fix the leak with correct parts (Priority: P2)

As the owner, I want the faulty joint or flexi repaired with new gaskets and correctly tightened fixings so the leak does not return.

**Independent Test**: With the engine running, there is no audible blow and no fresh soot at any joint; the exhaust note is normal.

**Acceptance Scenarios**:
1. **Given** a leaking joint, **When** the old gasket is replaced with a new one and the fixings are tightened to spec, **Then** the joint no longer leaks.
2. **Given** a failed or damaged flexi, **When** it is replaced, **Then** the system seals and the flexi is not left stressed or kinked.

---

### User Story 3 - Verify and recheck (Priority: P3)

As the owner, I want to recheck the repair after some driving so I know it has settled and will pass the MOT emissions test.

**Independent Test**: After a short drive and heat cycles, fixings are rechecked and still tight, and no leak has appeared.

---

### Edge Cases
- Seized or rounded bolts and nuts: penetrating oil, heat, or replacement fixings; consider replacing studs.
- Leak is at a different part of the system than expected (manifold, catalytic converter, silencer): raise a new task.
- Flexi replacement requires cutting or a full section: decide between a bolt-on section and a full replacement part.
- Leak was disturbed by other work (for example underside rust work): recheck joints after that work.

## Requirements

### Functional Requirements
- **FR-001**: The leak location MUST be identified before any parts are bought.
- **FR-002**: Gaskets MUST be replaced with new ones; old gaskets MUST NOT be reused.
- **FR-003**: Fixings MUST be tightened properly (to manufacturer torque if known) and rechecked after a heat cycle.
- **FR-004**: A failed flexi MUST be replaced rather than patched.
- **FR-005**: Work MUST be done with the car on axle stands and the exhaust cold.
- **FR-006**: The repair MUST be logged with date, parts used and photos.

### Key Entities
- **Exhaust Joint**: a flange, clamp or connection, with gasket and fixings.
- **Flexi Section**: the flexible pipe section, with condition and replacement status.
- **Repair Log Entry**: date, location, action, parts, notes.

## Success Criteria
- **SC-001**: No audible exhaust blow on cold start or under load.
- **SC-002**: No fresh soot marks at any joint after a week of driving.
- **SC-003**: The car passes the MOT emissions and exhaust check.

## Assumptions and Auto-Answered Questions (for owner review)

| # | Question | Assumed answer |
|---|----------|----------------|
| 1 | Where is the leak? | Unknown; probably the flexi or a gasketed joint, per the advice received. |
| 2 | Who does the work? | Owner, DIY, on a driveway with axle stands. |
| 3 | Is the car safe to drive meanwhile? | Assumed yes for short trips, but exhaust gas leaks should be fixed promptly; avoid long drives with windows closed if fumes enter the cabin. |
| 4 | Part sourcing? | New gaskets plus a replacement flexi or section if inspection shows it has failed. |
| 5 | Priority vs rust feature? | Treated as a separate, smaller feature; can be done in parallel on the same stands session. |
| 6 | Engine/exhaust specifics? | Confirmed by the owner: 5-door Sportback, 2.0 TFSI (BWA), RHD, 6-speed DSG, believed 8P. The exact exhaust layout still needs checking on the car. |

## Reference Links

Full list in [docs/reference.md](../../docs/reference.md). The most useful for this feature:

- [Autodoc: Changing exhaust flex pipe on an Audi A3](https://club.autodoc.co.uk/manuals/exhaust-system/flex-pipe/audi/a3) (generic A3 guide, check it matches the 8P)
- [Video: Audi A3 exhaust silencer replacement (8PA)](https://www.youtube.com/watch?v=c8Sxwbq86Eg)
- [Video: VW / Audi exhaust sleeve and clamp replacement guide](https://www.youtube.com/watch?v=DltEOHxOVSk)
- [Images: Audi A3 8P exhaust system layout](https://www.google.com/search?tbm=isch&q=Audi+A3+8P+exhaust+system+layout)
- [Images: Audi A3 2.0 TFSI BWA exhaust flexi](https://www.google.com/search?tbm=isch&q=Audi+A3+2.0+TFSI+BWA+exhaust+flexi)
- [Videos: Audi A3 exhaust flexi replacement](https://www.youtube.com/results?search_query=Audi+A3+2.0+TFSI+exhaust+flexi+replacement)
