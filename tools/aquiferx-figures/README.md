# Aquifer Analyst documentation figures

Scripts that make the app screenshots used in `docs/aquiferx/`.

## Screenshots

`shots.mjs` drives Aquifer Analyst in headless Chrome with puppeteer-core and saves full-resolution PNGs to `raw/`, using the app's
Sample Data. It needs a local build of the app served on port 5198, from a clone of
[geoglows/aquiferx](https://github.com/geoglows/aquiferx):

```
cd ../../../aquiferx && npx vite build && npx vite preview --port 5198 --strictPort
```

Then, in this folder:

```
npm install puppeteer-core
node shots.mjs raw                      # every shot
node shots.mjs raw region,multiwell     # just these steps
./webp.sh                               # raw/*.png -> docs/static/images/aquiferx/*.webp
```

`AQX_URL` points the script at another address, such as the deployed preview. The steps are `home`, `overview`, `panel`, `region`,
`mapparts`, `menu`, `multiwell`, `nested`, `filter`, `datatype`, `mydata` and `settings` for Part 1, `adddata`, `usgslevels` (a real download from the USGS), `wqpcleanup` (a real download from the Water Quality Portal), `wq` and
`edit` for Part 2, `chart`, `mavg`, `trends`, `trendwells` and `trendwindow` for Part 3, `mapintro`, `maps`, `mapstats` (only the storage change and statistics charts of `maps`), `mapquality`, `mapwizard`, `wizardshot` and `wizardsteps` for Part 4, `impute`, `imputechart` (only its three charts), `imputerun`, `modelwells`, `modelinfo` and `wizardshot` for Part 5, and
`casedata`, `casestudy`, `casewells` (only its first picture, the two labeled wells) and `casemaps` (only the maps of 1992, 1979 and 1980) for Part 6; each names the shots it saves in the script. The browser profile in `.chrome-profile/` keeps the app's My Data and its remembered settings
between runs, so every page load clears the remembered map display (wells, labels, filters) and every step picks its data set.

Each shot is checked before it is saved. Chrome sometimes leaves a column or row of basemap tiles unpainted though the page has
loaded and placed them, more often with the GPU, so it runs without it. The map's background is painted magenta, so any such gap shows
up in the picture; the script then decodes the tiles again and retakes the shot, and stops with an error if the map stays blank.

The Part 2 steps import the files in `practice/`, which `make-practice.py` downloads and builds from public data: the Census
Bureau's county outlines, California DWR's Bulletin 118 basins and its periodic groundwater levels, and the Water Quality Portal
(`python3 make-practice.py`; it needs shapely and geopandas, and keeps the downloads in `.cache/`). It also writes the zip the pages
link to. `adddata` deletes everything in the browser profile's My Data and builds a Monterey County region from them; `wq` adds a
Pajaro Valley region; `edit` works in the Monterey County region, so run the three in that order. The water quality import looks up
ground elevations for the wells it makes, so it needs a network connection.

Part 6's case study works in the Monterey County region as `adddata` leaves it. `casedata` downloads that region with its menu's
Download to `docs/static/files/aquiferx/monterey-county.zip`, the file the case study links to, and refuses if the region already holds
maps or models; run it right after `adddata`. `casestudy` deletes everything in My Data, restores the zip as a reader would, and runs
Spatial Analysis, Impute Gaps and Spatial Analysis again on the East Side Aquifer with the defaults, taking the shots as it goes. Its
cross section needs a network connection for the ground surface.

`mapquality` maps chloride in the Rio Cobre aquifer, Jamaica. That region isn't public, so the step needs `AQX_QUALITY_ZIP`, the path of
its backup zip in the private companion repo (`handoff/figures/jamaica-chloride.zip`), and is skipped without it. It deletes everything
in the browser profile's My Data first. `mapqualityshot` retakes the picture from the maps already made.

`webp.sh` writes WebP copies at quality 86, reduced to 1800 px wide when the PNG is wider, which is what the pages use.

## Diagrams

`diagrams.py` draws the two figures on Preparing Your Files from the files in `practice/`, so run `make-practice.py` first. It writes
editable SVGs to `docs/static/images/aquiferx/diagrams/` and renders 2x PNGs next to the pages' other images with Inkscape, the same way
as the GRACE diagrams. It needs shapely, and Inkscape at `/Applications/Inkscape.app`.

```
python3 diagrams.py     # files-map.png and files-links.png
```

The aquifer names on the map are placed by hand for the practice region, so check them if the practice files change.

`gaps.py` draws the made-up example on Running a Spatial Analysis with the same helpers, and also needs numpy.

```
python3 gaps.py         # gap-map.png
```

`dates.py` draws the wells' values and the maps on three dates for Interpolation Methods, from the Escalante sample maps in the app
repo next to this one. Run it again if those sample maps change.

```
python3 dates.py        # map-dates.png
```

`kriging.py` draws the variogram models for Interpolation Methods, and the weights of the wells at one cell of the Escalante sample
maps, from the app's formulas and default settings. Run it again if those or the sample maps change. It needs numpy and scipy.

```
python3 kriging.py      # kriging-models.png and kriging-weights.png
```

`storage.py` draws the storage coefficient and the volume between two of the Escalante sample maps for Storage Change. Run it again if the
sample maps change. It needs numpy, scipy and shapely.

```
python3 storage.py      # storage-coefficient.png and storage-volume.png
```

`imputed-maps.py` draws the December 1998 maps of the East Side Aquifer for Making Maps from Imputed Data, from `imputed-maps.json`,
which holds the two maps of the case study, and two wells' readings and filled records. Take them again from the `casestudy` step's maps if the app's MC+LNN changes.

```
python3 imputed-maps.py # imputed-maps.png and imputed-wells.png
```

`method.py` draws the diagrams of the steps and the tests in How MC+LNN Works, from `method-data.json`, which `method-data.ts` makes from the
Utah sample data with the app's own code. Run both again if the data or the app's MC+LNN changes. The commands are at the top of each.

```
python3 method.py       # mclnn-neighbors.png, mclnn-table.png, mclnn-learn.png, mclnn-fill.png, mclnn-network.png, mclnn-beyond.png, mclnn-sixths.png and mclnn-hidden.png
```

`imputation.py` draws the steps of MC+LNN for How MC+LNN Works, and two tests with hidden readings for Gaps in Well Records. The tests'
numbers are in `hidden-check.json` (readings hidden inside a record) and `ends-check.json` (10 years hidden before or after a record), which
`hidden-check.ts` and `ends-check.ts` make with the app's own code. Run them again if the Utah sample data or the app's MC+LNN
changes. Their commands are at the top of each.

```
python3 imputation.py   # impute-steps.png, gap-one-well.png, impute-hidden.png and impute-ends.png
```
