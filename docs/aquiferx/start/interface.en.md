# The App Interface

Aquifer Analyst runs in your web browser and keeps your data there, with nothing to install and no server that receives your files.
The window has four parts: the control panel on the left, the map, the three analysis buttons at the top right of the map, and the
chart panel under the map.

## Opening the app

Open [apps.geoglows.org/previews/aquiferx](https://apps.geoglows.org/previews/aquiferx){:target="_blank"} in a current version of
Chrome, Edge, Firefox or Safari. Nothing needs to be installed. **Sign in** connects your GEOGLOWS account, which all the apps on
apps.geoglows.org share. You don't need it for anything in Aquifer Analyst.

![Aquifer Analyst on opening](../../static/images/aquiferx/app-home.webp)

The window opens with a **control panel** on the left and a **map** of the regions on the right. Once a region is open, selecting one
of its wells adds a **chart panel** under the map (see [Chart panel](#chart-panel)).

## Control panel

![The control panel with the Oregon region and its Williamson aquifer open, and the three dots of Oregon's menu](../../static/images/aquiferx/app-panel.webp){ align=right width="320" }

From top to bottom:

- **GEOGLOWS logo.** Opens apps.geoglows.org, where the other GEOGLOWS apps are listed.
- **Sign in.** Your GEOGLOWS account, as above.
- **Settings** (the gear). Light or dark colors, the size of map labels, how much space My Data takes in the browser, and deleting all of
  My Data. See [Sample Data and My Data](my-data.md#settings).
- **Sample Data / My Data.** Switches which set of regions the tree and the map show. Sample Data holds ready-made regions that can't
  be changed. My Data holds the regions you add. In My Data, three buttons sit under the switch, **Add Data**, **Back up** and
  **Restore**, with a line that says when you last backed up. See [Sample Data and My Data](my-data.md).
- **Regions.** The tree of regions. Click a region to open it and list its aquifers, and click an aquifer to show its wells. Under each
  aquifer are the water table maps and gap-filling models saved for it. Point at a region, map or model to see three dots at the end of
  its row, as on Oregon in the picture, and click them to open its menu. In Sample Data, a region's menu can copy it to My Data,
  download it, or hide its outline, and a map's or model's menu has **Get Info**, which shows its settings. In My Data, the menus can
  also edit and delete, a region's menu can look up missing well elevations, and aquifers have a menu too, to rename or delete them
  (see [Exploring a Region](exploring.md#the-region-menu)).
- **Data type.** Shown only when the open region has more than one kind of measurement, such as water levels and nitrate. It picks
  which one the map, the chart and Spatial Analysis use.
- **Show on map.** Turns the wells on and off, and labels each aquifer or well with its name or ID. The label size is in Settings.
- **Filter wells.** Hides wells with fewer than a given number of measurements, or wells with no measurement in a span of
  years. See [Exploring a Region](exploring.md#labels-and-filters).

<div style="clear: both"></div>

## Map

The bar along the top of the map shows where you are: **Home**, then the open region, aquifer and well. Click any step to go back to it.

![The location bar with a well selected](../../static/images/aquiferx/map-breadcrumb.webp){ width="542" }

![Zoom buttons and the frame button](../../static/images/aquiferx/map-zoom.webp){ align=left width="46" style="margin: 0 18px 12px 0" }
**Zoom** with the **+** and **−** buttons, the mouse wheel, or a pinch on a trackpad, and drag the map to pan. The button under them
zooms back to fit whatever is open: the aquifer, the region, or all regions at Home. When the chart panel opens, the map refits by
itself to keep the aquifer in view, unless you have zoomed or panned since.

<div style="clear: both"></div>

![The basemap menu](../../static/images/aquiferx/map-basemap.webp){ align=left width="259" style="margin: 0 18px 12px 0" }
**Basemap**, the button at the top right, opens the list of background maps: Esri's topographic map (the default), Esri
imagery, streets, light gray, dark gray and terrain, and OpenStreetMap.

<div style="clear: both"></div>

![Well search with its matches](../../static/images/aquiferx/map-search.webp){ align=left width="272" style="margin: 0 18px 12px 0" }
**Search wells**, the box at the top left once an aquifer is open, lists the wells whose name or ID matches what you type. Use
the arrow keys and **Enter**, or click a match, to select the well and zoom to it.

<div style="clear: both"></div>

![The wells legend](../../static/images/aquiferx/map-legend.webp){ align=left width="192" style="margin: 0 18px 12px 0" }
**The legend** explains the colors of the well markers. The colors change when trends are on (see [Trends](../timeseries/trends.md)).

<div style="clear: both"></div>

**Clicking** on the map opens what you click: a region's outline opens the region, an aquifer shows its wells, and a well is plotted in
the chart panel. Clicking an empty spot inside the open aquifer clears the selected wells. Clicking part of the region outside every aquifer
goes back to the region. A click inside the open region keeps you in it, even where another region's outline overlaps it.

## Analysis buttons

Three buttons at the top right start the analyses. Each appears once there is something for it to work on.

![Analyze Trends](../../static/images/aquiferx/button-trends.webp){ align=left width="44" style="margin: 0 18px 12px 0" }
**Analyze Trends**, once a region is open, colors wells and aquifers by how fast their water levels are changing. See [Trends](../timeseries/trends.md).

<div style="clear: both"></div>

![Spatial Analysis](../../static/images/aquiferx/button-spatial.webp){ align=left width="44" style="margin: 0 18px 12px 0" }
**Spatial Analysis**, once an aquifer is open, interpolates maps of the water table. See [Running a Spatial Analysis](../spatial/running.md).

<div style="clear: both"></div>

![Impute Gaps](../../static/images/aquiferx/button-impute.webp){ align=left width="44" style="margin: 0 18px 12px 0" }
**Impute Gaps**, once an aquifer is open and water table elevation is the data type, fills the gaps in well records. See [Gaps in Well Records](../imputation/gaps.md).

<div style="clear: both"></div>

## Chart panel

The chart panel opens under the map when you select a well, and plots the measurements of the selected wells (see
[Exploring a Region](exploring.md#the-chart-panel)).

![The chart panel](../../static/images/aquiferx/app-chart.webp)

The panel can hold more than one chart. When it does, tabs above the chart switch between them:

- **Water Level**, or the name of the data type, plots the selected wells, as above.
- **Storage Change** plots the change in groundwater storage when a water table map is open.
- **Raster Statistics** plots, for each date of an open map, the mean and spread of the well values the map was made from.
- **Cross Section** plots a profile through the map once you draw one.

For more on these charts, see [The Time Series Chart](../timeseries/chart.md) and [Viewing the Maps](../spatial/maps.md).
