# ScrapHeapA3

Project tracking for keeping a 2006 Audi A3 Sportback (5-door) 2.0 TFSI (BWA engine, 6-speed DSG, RHD, believed 8P, UK car) solid and MOT-legal, managed with the Spec Kit layout.

Parts, areas, videos and images to help identify things: [docs/reference.md](docs/reference.md). How photos are annotated and stored: [docs/annotating-photos.md](docs/annotating-photos.md).

![Underside overview with the 13 checklist areas numbered](images/reference/underside-overview.png)

## Structure
- `.specify/memory/constitution.md`: project principles
- `specs/001-underside-rust/`: the "Underside rust" feature (spec, plan, tasks)
- `specs/002-exhaust-blow/`: the "Exhaust blow" feature (spec, plan, tasks)
- `specs/003-monthly-underside-check/`: the monthly underside check (spec, plan, tasks)
- `specs/005-dec-2026-photo-repairs/`: area-by-area repair and maintenance tasks from the December 2026 photos
- `specs/004-tools-needed/`: the tools needed (spec, plan, tasks, and the master list in `tools.md`)
- `logs/underside-checks/`: monthly check logs, starting from `TEMPLATE.md`
- `photos/`: clean copies of photos (location metadata removed)
- `images/`: `reference/` for diagrams, `annotated/` for marked-up photos
- `tools/`: small Python scripts for the diagram, stripping photo metadata and annotating photos

## Features
- **001 Underside rust**: seal and protect the rotted driver's side arch/sill area, inspect the full underside, and keep the car on the road for 3-5 years before any welding is needed.
- **002 Exhaust blow**: find and fix the exhaust leak, most likely a failed flexi, reused gaskets or loose joints.
- **003 Monthly underside check**: a repeatable monthly check of every side of the underside, with photos, ratings and escalation rules.
- **004 Tools needed**: a master list of tools, PPE and materials, with what is already owned marked Acquired.

## Goal
Keep the car on the road for the next 3-5 years. The owner cannot weld, so paid welding is a last resort; early detection and cheap DIY fixes come first. Bodywork waits for dry weather.

## Update 24 Dec 2026

Photos of the driver's side show structural-looking rust at the front sill end and the rear box section. The MOT manual does not accept glued or riveted patches on load-bearing metal, so a welding quote is now part of the plan (feature 001, Phase 6). See [`docs/lifting-and-support.md`](docs/lifting-and-support.md) for where not to put a jack or stand in the meantime.

MOT history: [`docs/mot-history.md`](docs/mot-history.md). Next MOT expires 24 Nov 2027.

## Guides

- [Printable how-to guides](guides/README.md): one A4 page per task
- [Do this next](docs/next-steps.md): the ordered to-do list
- [Probe guide](docs/probe-guide.md): how to test each area
- [Monthly routine](docs/monthly-routine.md)
- [Exhaust leak test plan](docs/exhaust-leak-test.md)
- [Repair priorities and costs](docs/repair-priorities.md)
- [Shopping list](docs/shopping-list.md)
- [Ramps: options and prices](docs/ramps.md)
- [Wear points at 194k miles](docs/wear-points.md)
- [Photo checklist](docs/photo-checklist.md)
- [Summary for helpers](docs/summary.md)
- [Exhaust parts notes](docs/exhaust-parts.md)
- [Lifting and support](docs/lifting-and-support.md)
- [MOT history](docs/mot-history.md)
