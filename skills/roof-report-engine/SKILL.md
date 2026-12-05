---
name: roof-report-engine
description: Reverse-engineered feature map of the roof-measuring tools sold in NZ (Nearmap, EagleView, Roofr, RoofSnap, RooferPro, iRoofing, Roofgraf, RoofScope) and how MRS Roof Intelligence rebuilds each one for $0 on NZ open data — roof outline, pitch/height/sloped area from LINZ LiDAR, automatic edge types (wall upstand, parapet, open edge/gutter, adjoining roof), and the measurement-report PDF page. Use when improving roof measuring, adding a competitor feature, building a roof/measurement report, or asked "what do Nearmap/EagleView do that we don't".
---

# Roof report engine (competitor features, rebuilt free)

Studied (listings + vendor pages, 2026-11-12): most tools are US/Canada-first (Roofr, RoofSnap,
iRoofing, EagleView, RoofScope); Nearmap is the serious NZ one (paid). We copy **features and
ideas**, never their code, data, imagery or report layouts.

| Their feature | Ours | Where |
|---|---|---|
| Roof outline from an address | LINZ building outlines (OSM import), 2.48M NZ buildings, self-hosted | `/api/app/geo/footprint`, skill [[nz-roof-map]] |
| Draw/edit on aerial imagery | Esri satellite + CARTO map, trace / drag / move / calibrate | `src/app/medir.tsx` |
| Pitch + true sloped area (Nearmap/EagleView 3D) | LINZ 1 m LiDAR DSM−DEM: height, median pitch, flat/pitched/mixed, sloped area | `backend/mrs-api/lidar/roof3d.py`, `POST /api/app/geo/roof3d` |
| Edge report: eaves / rakes / ridges (EagleView) | **Flat-roof edges** from heights across each side: wall upstand · parapet · open edge/gutter · adjoining roof · not read | `edges()` in roof3d.py |
| Measurement report PDF | "Roof measurement report" page: to-scale drawing, side letters + lengths coloured by edge, N arrow, scale bar, plan/sloped area, perimeter, pitch, height, edge totals with what each needs | `src/lib/report.ts` → appended in `src/lib/pdf.ts` |
| Measure from blueprints (iRoofing) | pdf.js reader: roof page + scale, areas & systems written on the plan | `planta`, `planta-resumo`, `src/lib/planInsights.ts` |
| Measure from photos (RoofSnap/iRoofing) | homography with a 1 m square (20.0 vs 20 m² tested) | `medir-foto` |
| AI roof condition (Nearmap) | partial: photo check = roof / flat / pitched only (no damage claims) | `foto.tsx`, mrs-vision |
| Walls/windows (Nearmap) | not needed for membrane work | — |

## Edge-type rule (roof3d.py `edges`)
For each side, sample the surface model along it: 1.0 m inside, on the edge, 1.8 m outside (medians).
`outside − inside > 1.0 m` → **wall** (upstand) · `rim − inside > 0.25 m and outside < inside − 0.8 m`
→ **parapet** · `outside < inside − 1.0 m` → **edge** (drop: gutter/eave/drip) · else **level**
(adjoining roof) · too few samples → **unknown**. Checked: 120 Ponsonby (terrace) = level/level/edge;
100 Carlton Gore Rd = edge/parapet/level/edge.

## Roof faces (plane detection) — our own code, method studied from GPL projects
References cloned for STUDY ONLY at `~/projects/roof-reference/` (3DBAG/roofer, LiangliangNan/PolyFit —
both GPL-3.0: never copy their code into the app; GPL-3 obligations come with distribution, AGPL
would also cover server use). Method we rebuilt in `facets()` (roof3d.py):
- grow a face from the flattest seed; a neighbour joins only if its normal is within **15°** of the
  face's fitted plane AND it lies within **0.4 m** of that plane; refit the plane every 10 cells;
- cells steeper than 60° are walls, not roof; faces under 4 cells are dropped;
- per face: least-squares plane → pitch and downhill direction (N/NE/…); sloped area = Σ cells/cos(pitch).
Checked: Waimate gable = 17.5° E + 17.5° W; Christchurch hip = 41–46° NW/SW/NE; Newmarket flat.
The first version compared to a drifting running mean and merged gables into one face — don't.

## Edge confidence
Each side gets `conf` = share of its cross-sections that agree with the verdict; sides < 2 m are
capped at 0.5. The report adds "(check on site)" below 0.7 instead of hiding the guess.

## Plan-based reports
`generateQuotePdf({ report })` takes an explicit report: `planta-resumo` passes the ticked written
areas (table + total); `planta-medir` passes the drawn outline (one shape) or the list of areas.

## Honesty rules
- Report only measured values; leave a row out rather than invent it (no waste %, no made-up pitch).
- Always say the source (LINZ outline / traced / plans; LiDAR year) and "confirmed at the free on-site inspection".
- Edge types are a guide from 1 m data; small sides (<0.5 m) and missing data read "Not read".
- Credit LINZ (CC BY 4.0) and OpenStreetMap wherever their data appears.

## Next ideas (not built)
- Multi-facet pitched roofs: segment planes (RANSAC on DSM) → per-facet pitch and ridge/hip/valley lengths.
- Drainage: outlet/sump positions from low points of the DSM on flat roofs.
- Change detection: compare LiDAR survey years for new extensions.
- LINZ aerial imagery (sharper) via the open `nz-imagery` bucket, rendered server-side.
