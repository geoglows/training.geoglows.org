# Nested Wells

Nested wells are wells at different depths in one borehole, or a few feet apart. Each one measures the water at its own depth. The app
keeps every well, so you can plot nested wells side by side (see [Exploring a Region](../start/exploring.md#nested-wells)). But a water
table map can use only one of them. Two water levels from different depths, averaged into one point, give a value that belongs to
neither. And two wells at one spot with different values leave the interpolation nothing sensible to draw between them.

After the Temporal step, Spatial Analysis looks for places where two or more of the wells that go on the maps are less than 20 m apart.
If it finds any, a **Nested Wells** step follows, which keeps one well at each place. If it finds none, the wizard goes straight to
the Spatial step. With Imputed Data, the wells that go on the maps are the model's wells, so the step looks among those. Escalante
Valley-Beryl-Enterprise in the Utah sample has four places among its 213 wells, each with two wells.

![The Nested Wells step for the 180/400 Foot Aquifer of the Monterey County practice region](../../static/images/aquiferx/map-places.webp){ width="900" }

## Choosing the well

The **Keep at each place** buttons set the rule:

- **Agrees best with nearby wells**, the default. Each of a well's readings in the maps' period is compared with an estimate from nearby
  wells: up to six wells within 8 km, not at a place themselves, that were read within 45 days of it, with the nearer ones weighted
  more. The well whose readings differ least, by the median, is kept. Only wells whose record covers at least half as much of the period
  as the best-covered well at the place take part, so a close match over a few years can't leave the place empty for the rest of the
  maps. A reading is compared only if at least three nearby wells were read near its date, and a well needs five compared readings. If a
  well at the place has fewer, the one with the most readings is kept.
- **Longest record** keeps the well whose record, from its first reading to its last, covers more of the period.
- **Most readings** keeps the well with the most readings in the period.
- **Shallowest well** or **Deepest well** goes by the [well depth](../data/wells.md#well-depth). If a well at the place has no depth,
  the one with the most readings is kept.

If the rule can't decide between wells, the one with the most readings in the period is kept.

The list shows each place, how far apart its wells are, and how the kept well was chosen. For each well it gives the depth, the readings
in the period, the record, and the median difference from nearby wells. Pointing at a difference shows how many readings were compared.
Click another well to keep it instead, or click the rule's own choice to go back to it. Changing the rule clears the wells you picked by
hand. The line under the list counts the wells left out of the maps. They stay in the region and on the map of wells.

The **Wells closer than** box sets the distance, 20 m to start with. The step stays in the wizard when you change it, so if a distance finds no
places, you can change it back.

The **Download the list (CSV)** button saves every well at those places, with the reason it was kept or left out. After the run, the wizard reports
the places and the wells left out, and the maps' Get Info records the rule, the places and how many wells were picked by hand (see
[Viewing the Maps](maps.md#managing-maps)).

## Mapping each depth

To map wells at different depths separately, make each depth its own aquifer (see
[Regions and Aquifers](../data/regions-aquifers.md#aquifers-at-different-depths)). This step only groups wells of the same aquifer.
