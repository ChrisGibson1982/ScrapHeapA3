# Annotated Photos: How This Works

Real photos of your own car beat any generic diagram. This is the workflow for turning them into marked-up references stored in the repo.

## Public repo warning
This repo is public, so anything committed is visible to everyone. Before committing a photo:
- Remove location data (phone photos usually carry GPS coordinates in their metadata). Use `tools/strip_exif.py`.
- Avoid number plates, house numbers and faces in the shot.

## Folders
| Folder | Contents |
|--------|----------|
| `photos/` | Clean copies of your photos, metadata removed. Never edited. |
| `images/annotated/YYYY-MM/` | Marked-up copies, plus a small `.json` file per image that records the markings so they can be tweaked and regenerated. |
| `images/reference/` | Generic reference images, such as the underside overview diagram. |

## Naming
`YYYY-MM_area_angle.jpg`, for example `2026-12_front-driver-arch_hole_closeup.jpg`. The annotated copy adds `_annotated` and lives in `images/annotated/YYYY-MM/`.

## Marking colours
| Colour | Meaning |
|--------|---------|
| Red | Damage (holes, open seams) |
| Amber | Check closer (peeling coating, unknown residue, suspect areas) |
| Green | Drain hole or access hole to inspect |
| Blue | Access point for cavity wax |

Numbers on each image match the legend printed underneath it.

## Workflow
1. Photograph the area: one wide shot showing where it is on the car, and one close-up. Use a torch, and wipe off mud first if you can.
2. Send the photos to Claude with the area number from the checklist (1 to 13, see the [overview diagram](../images/reference/underside-overview.png)) and any question, such as "circle the drain holes I should check on the driver's sill".
3. Claude adds a marked-up copy in `images/annotated/YYYY-MM/` and tells you what each marking is.
4. Link the annotated image in that month's log.

If you would rather do it yourself:
```
python3 tools/strip_exif.py my-photo.jpg photos/2026-12_area_angle.jpg
python3 tools/annotate_photo.py images/annotated/2026-12/2026-12_area_angle.json
```
The second command reads a JSON file listing shapes (ellipse, rect or polygon), their pixel coordinates, a colour, a badge position and a label. The existing `2026-12_front-driver-arch_hole_closeup.json` is a worked example. Both scripts need Pillow (`pip install Pillow`).

## Worked example
[Front driver's side arch hole, December 2026](../images/annotated/2026-12/2026-12_front-driver-arch_hole_closeup_annotated.jpg)
