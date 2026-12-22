# Water Quality

Besides water levels, a region can hold water quality measurements at the same wells, such as nitrate or arsenic. You can import them
from a file, or in the United States download them from the Water Quality Portal. The chart plots them and Spatial Analysis maps them,
as for water levels. Analyze Trends and Impute Gaps work only on water levels.

## Data types

Every region has one built-in type of measurement, **water table elevation**, in the region's length unit. Anything else measured in a
well is another **data type**. It is either one of the standard parameters in the app's **catalog**, or a **custom type** you define for
a region. A region has a type once it has measurements of it, and from then on the type appears in the panel's **Data type** list (see
[Exploring a Region](../start/exploring.md#data-types)). Each type's measurements are kept in their own file in the region, such as
`data_nitrate.csv` for nitrate.

## The catalog

The catalog holds 38 standard parameters, each with a fixed code and unit. Values in files you import must already be in that unit.
The app converts units in [Water Quality Portal](#downloading-from-the-water-quality-portal) downloads, but not in your own files.
**View Catalog** in Add Measurements, and **Browse Catalog** in the [Custom Data Types](#custom-data-types) window, list the parameters
with a search box.

For reference, the catalog also gives the US EPA drinking water standard and the WHO guideline value where there is one, in the
parameter's unit. The EPA value is the enforceable maximum contaminant level, unless it is marked **S** or **AL**. **S** is a secondary
standard, set for taste, odor or staining. **AL** is the action level that calls for treatment, for lead and copper.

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

Nitrogen and phosphorus compounds are given as the nitrogen or phosphorus they contain, as is usual in the United States. For example,
10 mg/L of nitrate as N is about 44 mg/L of the nitrate ion. The WHO gives its nitrate and nitrite values for the whole ion, 50 mg/L and
3 mg/L, and the table converts them to N.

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

- **Results that aren't numbers** are dropped. The portal reports a result below the detection limit as text, so those are lost.
- **Sample fraction.** For some parameters the catalog prefers one fraction, and results for the other fraction, or with no fraction
  given, are dropped. It keeps filtered results (**Dissolved** in the portal) for nitrate, nitrite, ammonia, phosphorus, the major
  ions, the metals, fluoride, boron and silica. It keeps unfiltered results (**Total**) for total nitrogen and total phosphorus.
- **Units.** Each result is converted to the catalog's unit: mg/L to µg/L, degrees Fahrenheit to Celsius, mS/cm to µS/cm, and
  nitrogen and phosphorus compounds reported as the ion (`mg/l asNO3`) to N or P. If a conversion is uncertain, the result is dropped.
  Examples are nitrate in plain `mg/l`, which some laboratories report as N and others as the ion, and dissolved oxygen in percent
  saturation.
- **Duplicates.** If more than one result is left for a well, date and parameter, the first one is kept.

A **WQP cleanup** note counts what was dropped at each step. Under **Details** it lists the units that were converted and dropped.

The results then go through the same [well matching](measurements.md#how-rows-find-their-wells) as an uploaded file, but by ID only. A
portal site that is already a well in the region, such as one from a [USGS well download](wells.md#downloading-wells-from-the-usgs),
matches it by ID. A USGS site number matches with or without its `USGS-` prefix. Every other site becomes a new well. It gets the
portal's site ID, which starts with the code of the agency that runs the site, and the well depth, where the portal gives one. The
download doesn't match by name or proximity, because that could join a nested well (at the same place as a well in the region, but at
another depth) to that well's record.

When you are happy with the results, click **Save Measurements** to add them to the region.

A site inside more than one aquifer outline, as where an aquifer is split by depth, can't be placed by its location. Unless the region
already has it, the download leaves it out with its results, as a [USGS well download](wells.md#wells-in-two-aquifers-in-a-download)
does. The **Download the list of wells (CSV)** button saves those sites with their depths and an empty `aquifer_id` column. Add them with
**Add Wells** and their aquifer IDs, then download again, and their results will match the wells by ID.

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
