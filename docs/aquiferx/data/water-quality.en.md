# Water Quality

A region can hold water quality measurements, such as nitrate or arsenic, along with its water levels. This page explains how the app
organizes them and what a water quality file looks like. It also shows how to download water quality data from the Water Quality Portal, if
the region is in the United States.

Once the data are in the region, you can plot them on the chart and map them with Spatial Analysis, just like water levels. Analyze
Trends and Impute Gaps work only on water levels.

## Data types

Each kind of measurement in a region is called a **data type**. There are three kinds:

- **Water table elevation**, which every region has
- **Catalog parameters**, the common water quality parameters that are built into the app, such as nitrate
- **Custom types**, which you create for anything that isn't in the catalog

When you import measurements of a new type, the app adds it to the region's **Data type** list. Pick a type there to see its measurements
on the map and the chart (see [Exploring a Region](../start/exploring.md#data-types)).

## Importing from a file

You import water quality data from a measurements file, the same kind of CSV file you use for water levels. The difference is that a water
quality file usually has more than one measurement in each row, because a water sample is tested for several things at once. Each row is
one sample, with a column for the date and a column for each thing that was measured:

| Well ID | Date | pH | TDS (mg/L) | Chloride (mg/L) | Nitrate (mg/L as N) |
|---------|------|----|------------|-----------------|---------------------|
| USGS-365709121500401 | 2013-02-05 | 7.2 | 147 | 10.7 | 0.458 |
| USGS-365709121500401 | 2018-04-04 | 7 | 177 | 12.1 | 0.497 |
| USGS-370055121485701 | 2013-01-08 | 7.7 | 232 | 8.38 |  |

The app imports all the columns together, and each one becomes its own data type in the region. If something wasn't measured in a sample,
leave the cell blank, like the nitrate in the last row.

Many measurements files also give the full details of the well at the start of each row, such as its name, location and depth. The details are repeated
for every sample from that well:

| Well ID | Station | Latitude | Longitude | Well Depth | Date | pH | TDS (mg/L) |
|---------|---------|----------|-----------|------------|------|----|------------|
| USGS-365709121500401 | 011S001E23N001M | 36.9526 | -121.8345 | 200 | <span style="white-space: nowrap">2013-02-05</span> | 7.2 | 147 |
| USGS-365709121500401 | 011S001E23N001M | 36.9526 | -121.8345 | 200 | <span style="white-space: nowrap">2018-04-04</span> | 7 | 177 |
| USGS-370055121485701 | 010S001E36N001M | 37.0155 | -121.8160 | 240 | <span style="white-space: nowrap">2013-01-08</span> | 7.7 | 232 |

With a file like this, you don't have to add the wells first. Check **File includes both well locations and measurements** when you import
it, and the app adds any wells that aren't in the region yet.

To import either kind of measurements file, follow the steps in [Measurements](measurements.md#uploading-a-measurements-file).

## The catalog

The catalog is the app's built-in list of 38 common water quality parameters. It gives each one a standard name and unit, so that nitrate,
for example, means the same thing in every region. When you import a file, you match each of its columns to a parameter in this list (see
[Data columns](measurements.md#data-columns)).

Check the units before you import a file. The app doesn't convert the values in your files, so they need to be in the unit the catalog
gives. If yours are in a different unit, convert them first. Water Quality Portal downloads are converted for you.

The table below lists all the parameters. To see the same list in the app, click **View Catalog** in the **Map data columns** panel when
you import a file. The last two columns are drinking water limits from the US Environmental Protection Agency (EPA) and the World Health
Organization (WHO). They are there for reference, and the app doesn't compare your data with them.

| Group | Parameter | Code | Unit | EPA | WHO |
|-------|-----------|------|------|-----|-----|
| Physical | pH | `ph` | — |  |  |
|  | Temperature | `temperature` | deg C |  |  |
|  | Specific Conductance | `conductivity` | µS/cm |  |  |
|  | Turbidity | `turbidity` | NTU |  | 5 |
|  | Total Dissolved Solids | `tds` | mg/L | 500 S | 1000 |
|  | Hardness | `hardness` | mg/L |  |  |
| Nutrient | Nitrate | `nitrate` | mg/L as N | 10 | 11.3 |
|  | Nitrite | `nitrite` | mg/L as N | 1 | 0.91 |
|  | Ammonia | `ammonia` | mg/L as N |  |  |
|  | Phosphorus | `phosphorus` | mg/L as P |  |  |
|  | Total Nitrogen | `total_nitrogen` | mg/L as N |  |  |
|  | Total Phosphorus | `total_phosphorus` | mg/L as P |  |  |
| Major Ions | Calcium | `calcium` | mg/L |  |  |
|  | Magnesium | `magnesium` | mg/L |  |  |
|  | Sodium | `sodium` | mg/L |  | 200 |
|  | Potassium | `potassium` | mg/L |  |  |
|  | Chloride | `chloride` | mg/L | 250 S |  |
|  | Sulfate | `sulfate` | mg/L | 250 S |  |
|  | Bicarbonate | `bicarbonate` | mg/L |  |  |
|  | Carbonate | `carbonate` | mg/L |  |  |
| Minor Metals | Arsenic | `arsenic` | µg/L | 10 | 10 |
|  | Iron | `iron` | µg/L | 300 S |  |
|  | Manganese | `manganese` | µg/L | 50 S | 400 |
|  | Lead | `lead` | µg/L | 15 AL | 10 |
|  | Copper | `copper` | µg/L | 1300 AL | 2000 |
|  | Zinc | `zinc` | µg/L | 5000 S |  |
|  | Chromium | `chromium` | µg/L | 100 | 50 |
|  | Selenium | `selenium` | µg/L | 50 | 40 |
| Minor Non-metals | Fluoride | `fluoride` | mg/L | 4 | 1.5 |
|  | Boron | `boron` | µg/L |  | 2400 |
|  | Silica | `silica` | mg/L |  |  |
| Microbiological | E. coli | `e_coli` | CFU/100mL | 0 | 0 |
|  | Fecal Coliform | `fecal_coliform` | CFU/100mL |  |  |
|  | Total Coliform | `total_coliform` | CFU/100mL |  | 0 |
| Other | Dissolved Oxygen | `dissolved_oxygen` | mg/L |  |  |
|  | Alkalinity | `alkalinity` | mg/L |  |  |
|  | Biochemical Oxygen Demand | `bod` | mg/L |  |  |
|  | Chemical Oxygen Demand | `cod` | mg/L |  |  |

An EPA value with no letter is the legal limit for public drinking water. The letters mark two other kinds:

- **S** is a secondary standard. It is set for taste, odor or staining.
- **AL** is an action level, used for lead and copper. Water systems have to act when it is exceeded.

Be careful with nitrate, because laboratories report it in two ways. Some give the weight of the nitrogen only, called **nitrate as N**.
Others give the weight of the whole nitrate molecule, called **nitrate as NO3**. The same water sample could be reported as 10 mg/L as N or
as 44 mg/L as NO3.

The app uses nitrate as N. If your file has nitrate as NO3, divide the values by 4.43 before you import it. Nitrite, ammonia and
phosphorus can also be reported in two ways, so check that yours are as N or as P, as shown in the table.

## Downloading from the Water Quality Portal

The [Water Quality Portal](https://www.waterqualitydata.us){:target="_blank"} (WQP) collects results from the USGS, the EPA and more than
400 state, tribal and local agencies. For a region in the United States, the **Water Quality (WQP)** source in Add Measurements
downloads results for wells inside the region.

![Water Quality Portal download, with two parameters picked and an estimate](../../static/images/aquiferx/data-wqp.webp){ width="704" }

To download, work down the window:

1. Click **Pick parameters** to open the list of catalog parameters the portal has. Tick the ones you want and click **Apply**.
2. **Scope**, in a region with aquifers: all the aquifers, or one.
3. **Start Date** and **End Date**: the last ten years, unless you change them.
4. **Sources**: all agencies, or the USGS only.
5. Click **Estimate** to ask the portal how many results and sites match. It counts everything in the rectangle around the region, but the
   download keeps only wells inside the aquifer outlines, so you end up with fewer. The portal refuses a query of more than 250,000
   results. If that happens, narrow the dates, the parameters or the scope.
6. Click **Download** to get the results.

![Choosing parameters to download](../../static/images/aquiferx/data-wqp-picker.webp){ width="704" }

The portal's results come from many laboratories. They use different units, and often report several results for one sample. The
download cleans them in four steps:

- **Results without a number** are dropped. This includes results below the detection limit, which the portal marks as `Not Detected`.
- **Sample fraction.** For some parameters the catalog prefers one fraction, and results for the other fraction, or with no fraction
  given, are dropped. It keeps filtered results (**Dissolved** in the portal) for nitrate, nitrite, ammonia, phosphorus, the major
  ions, the metals, fluoride, boron and silica. It keeps unfiltered results (**Total**) for total nitrogen and total phosphorus.
- **Units.** Each result is converted to the catalog's unit: mg/L to µg/L, degrees Fahrenheit to Celsius, mS/cm to µS/cm, and
  nitrate as NO3 to nitrate as N, and other nitrogen and phosphorus compounds the same way. If a conversion is uncertain, the result is dropped.
  Examples are nitrate in plain `mg/l`, which doesn't say whether it is as N or as NO3, and dissolved oxygen in percent
  saturation.
- **Duplicates.** If more than one result is left for a well, date and parameter, the first one is kept.

When the download finishes, the **WQP cleanup** note shows how many results were kept, and how many were dropped at each step. Click **Details**
to see which units were converted.

![The WQP cleanup note after a download](../../static/images/aquiferx/wqp-cleanup.webp){ width="644" }

To see every result that was dropped, click **Download the details, row by row (CSV)**. Each line of the file gives the reason, the well, the
date and the parameter, along with the value, unit and sample fraction from the portal. The link appears only if something was dropped.

The results then go through the same [well matching](measurements.md#how-rows-find-their-wells) as an uploaded file, but by ID only. A
portal site that is already a well in the region, such as one from a [USGS well download](wells.md#downloading-wells-from-the-usgs),
matches it by ID. A USGS site number matches with or without its `USGS-` prefix. Every other site becomes a new well. It gets the
portal's site ID, which starts with the code of the agency that runs the site, and the well depth, where the portal gives one. The
download doesn't match by name or proximity, because that could join a nested well (at the same place as a well in the region, but at
another depth) to that well's record.

When you are happy with the results, click **Save Measurements** to add them to the region.

If a new site is inside two aquifer outlines, the app can't tell which aquifer it belongs to, so the download leaves out the site and its
results. A notice says how many sites were left out. To add them, click **Download the list of wells (CSV)** in the notice, fill in the
`aquifer_id` column, and add the file with **Add Wells** (see [Wells](wells.md#wells-in-two-aquifers-in-a-download)). Then run the
download again, and it finds the wells by their IDs.

## Custom data types

If the catalog doesn't have a parameter, such as trichloroethylene or a lab's own index, import it as a **custom type**. In **Map data
columns** in Add Measurements, set the column's type to **+ New custom type** and fill in:

- **Code.** Lowercase letters, digits and underscores, up to 20 characters, such as `tce`. It names the type's file, and it can't be a
  catalog code.
- **Name.** The name shown in the Data type list and on charts.
- **Unit.** The unit shown beside the name.

A custom type is created only by importing data for it. After that, imports into your other regions suggest it for columns with the
same name, so your codes stay the same across regions.

The gear on the **Measurements** card of the Add Data window opens **Custom Data Types**, which lists the region's custom types. There
you can rename a type, change its unit, or delete it with all its measurements. Changing the unit changes only the label shown with the
values. It doesn't convert them.
