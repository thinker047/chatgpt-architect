# Triangle House — Hyderabad multi-file Blender project

## Run
Install Blender 4.2+ (Blender 4.5+ recommended). From this folder:
`blender --python main.py`
Or open `main.py` in Blender's Scripting workspace and Run Script.
Output: `output/triangle_house_hyderabad.blend` and `.glb`.

## Explore
In the 3D viewport press `N` and select the **Triangle House** tab:
- Show / hide architecture, structure, envelope, interiors, electrical, plumbing, HVAC and landscape.
- Interior cutaway hides roof mass.
- Exploded systems view separates disciplines.
- Reset transforms restores exploded objects.
- Play 360 orbit animates the orbit camera.
Standard Blender navigation: middle mouse orbit, Shift+middle mouse pan, wheel zoom.
Named cameras: `CAM_ISOMETRIC`, `CAM_TOP`, `CAM_INTERIOR`, `CAM_COURTYARD`. Select camera and use Numpad 0.

## Scope and caveats
The footprint (9.2 m x 8.5 m right-triangle envelope), courtyard, rooms, fixture coordinates and service routes are provisional modelling assumptions, not measured original dimensions. Some geometry is schematic and requires inspection and refinement in Blender. No structural member sizes, electrical cable sizes, breaker ratings, pipe sizes, drainage falls, tank capacities or HVAC loads are calculated. The model is not construction-ready.

Research basis: Brown Urbanism original project page; BIS SP 7:2026; BIS IS 732:2019; Telangana BuildNow / TG-bPASS. See DESIGN_BASIS.md.
