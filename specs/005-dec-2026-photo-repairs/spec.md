# Feature Specification: Repairs and Maintenance from the December 2026 Photos

**Feature Branch**: `005-dec-2026-photo-repairs`
**Created**: 2026-12-24
**Status**: Draft
**Vehicle**: 2006 Audi A3 Sportback (5-door) 2.0 TFSI (BWA), 6-speed DSG, RHD, believed 8P (see [reference](../../docs/reference.md))

## Summary

On 24 Dec 2026 the owner photographed the driver's side (front and rear), the rear passenger side and the front passenger side. This feature turns what those photos show into area-by-area repair and maintenance tasks, ordered by risk.

Owner constraints: cannot weld, paid welding is a last resort, goal is 3-5 more years on the road. Dry-weather work waits until the weather turns (see feature 001). The MOT manual does not accept glued, riveted, filled or brazed repairs on load-bearing metal; patches there must be continuously seam welded (see the update in feature 001).

Findings log: [`logs/underside-checks/2026-12.md`](../../logs/underside-checks/2026-12.md). Annotated photos: `images/annotated/2026-12/`. Photos: `photos/`.

## Findings by Area

| Area | Finding | Condition | Approach |
|---|---|---|---|
| Front driver's sill end and arch (area 3) | Large opening with daylight, pits and holes, delaminating sill seam, mud and moss packed in | **Perforated, structural** | Welder quote; stop water and mud in the meantime |
| Rear driver's arch, box section and rail (area 4) | Split seams, cracked box section, flaking arch lip, next to a large bolt | **Suspected structural** | Probe, measure against the 30cm rule, welder quote |
| Front passenger sill seam and sill end | Seam cracked and open with rust inside, cracked bung, gap to the undertray with dirt, no hole seen | **Early, still treatable** | Clean, probe, treat, wax, reseal |
| Rear passenger rail end and seam | Seam splitting at the rail end, rusty patch with peeling underseal, slit along a lower edge | **Early to moderate** | Probe first, then treat and wax, or add to the welding quote if it fails the probe |
| Rear passenger subframe and trailing arm mounts | Surface rust and dirt, brake line and exhaust hanger intact | **Surface** | Clean, treat, wax, monitor |
| Rear silencer | Crack along the top seam | **Fault** | Add to the exhaust feature (002) |
| Fibre sill covers and rear underfloor panel | No clear rust visible | **Not seen behind** | Peek behind the covers when the car is up |

## User Scenarios & Testing

### User Story 1 - Know how bad each area is (Priority: P1)

As the owner, I want a screwdriver-probe result for every area in the table so I know what is sound, what can be treated and what needs a welder.

**Acceptance Scenarios**:
1. **Given** an area in the table, **When** probed, **Then** it is recorded as Firm, Soft or Holed with a photo.
2. **Given** a Soft or Holed result near a mounting, **Then** it goes into the welding quote.

### User Story 2 - Slow the early damage (Priority: P2)

As the owner, I want the passenger side and surface-rust areas cleaned, treated and waxed so they stay out of MOT failure territory for 3-5 years.

**Acceptance Scenarios**:
1. **Given** a Firm area, **When** it is cleaned, treated and waxed, **Then** it is logged and rechecked monthly.

### User Story 3 - Get the structural areas fixed or decided (Priority: P1)

As the owner, I want quotes for the structural areas so I can decide between full repair, partial repair or another plan.

## Requirements

- **FR-001**: Every area in the findings table MUST be probed and logged before any repair coating is applied over it.
- **FR-002**: Non-welded repairs MUST only be used on non-structural panels (see the constitution).
- **FR-003**: Treated areas MUST be rechecked in the monthly check (feature 003).
- **FR-004**: The owner MUST NOT put a jack or stand on a point beside damage (see [lifting guide](../../docs/lifting-and-support.md)).

## Assumptions and Auto-Answered Questions (for owner review)

| Question | Assumed answer |
|---|---|
| Is the passenger side worth treating before the driver's side is quoted? | Yes. It is cheap, and it stops the damage getting worse while waiting for quotes. |
| Should the rear passenger seam be welded now? | Not until it fails the probe. Wax and monitor first. |
| Is the orange jack head in the photos carrying weight? | Unknown. Asked in chat. |
| Is it worth welding the whole car? | Undecided. Depends on quotes and what the car is worth. |

- [Probe guide](../../docs/probe-guide.md)
- [Exhaust parts notes](../../docs/exhaust-parts.md)

## Reference Links

- [MOT manual: body structure and corrosion](https://www.gov.uk/guidance/mot-inspection-manual-for-private-passenger-and-light-commercial-vehicles/6-body-structure-and-general-items)
- [Lifting and support guide](../../docs/lifting-and-support.md)
- [Reference links](../../docs/reference.md)
