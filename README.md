America's wheat harvest peaked in 1981. India now grows twice as much, and Russia half as much again. This dataset shows how much wheat each country grew, and on how much land, by year since 1961.

## What stands out

- **America has given up half its wheat land.** It harvested 76 million tonnes from 33 million hectares in 1981, and 54 million from 16 million in 2024.
- **India went from a third of America's harvest in 1961 to twice as much:** 113 million tonnes in 2024.
- **Russia pulled ahead of America in 2014** and has stayed there.
- **China grows the most, 140 million tonnes,** on less land than in 1961. Back then an American hectare gave three times as much wheat as a Chinese one. Now China's gives 70% more.

## Data

- `data/countries.csv`: one row per country and year, with the harvest in tonnes, the land in hectares, the yield and the share of the world's harvest.
- `data/world.csv`: the same for the whole world.

## Caveats

- **Russia's figures for 2023 and 2024 are not official.** FAO takes them from other sources. The status columns say which figures are official.
- **The Soviet Union appears until 1991,** then its former republics one by one.
- **The file runs to 2024.** FAO publishes each year's figures about a year later.

## Source and licence

FAO. 2025. [FAOSTAT: Crops and livestock products](https://www.fao.org/faostat/en/#data/QCL). Accessed on 27 December 2026. Licence: CC-BY-4.0. FAO's [database terms](https://www.fao.org/contact-us/terms/db-terms-of-use/en/) add that the data must not be used to suggest FAO's endorsement or to promote a company or its products. We kept the wheat rows, put the figures side by side and worked out each country's share of the world's harvest; FAO does not endorse this copy.

See also [rice production by country](https://datahub.io/core/rice-production) and [crop yields by country](https://datahub.io/core/crop-yields).

## Upkeep

Updated annually: a job looks for FAO's new file five times a year and checks that the countries add up to FAO's total. Figures quoted here and in the chart text are for 2024 unless they say otherwise.
