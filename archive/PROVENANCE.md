# Provenance

`wheat.csv.gz` (sha256 and dates in `sources.json`): every wheat row, unchanged, from FAO's bulk file "Crops and livestock products", https://bulks-faostat.fao.org/production/Production_Crops_Livestock_E_All_Data_(Normalized).zip (34 MB, not kept). The data file inside is dated 23 December 2025; FAO's catalogue gives 31 December 2025 as its last update. Retrieved 27 December 2026 with User-Agent `DataHub (+https://datahub.io)`. The scheduled job replaces this file and `sources.json` when FAO publishes a new one.

Licence (https://www.fao.org/contact-us/terms/db-terms-of-use/en): "Unless specified otherwise in their metadata or webpage, all datasets disseminated through FAO corporate statistical databases (see examples in Annex 1) are licensed under the Creative Commons Attribution-4.0 International licence (CC BY 4.0)", with further terms: no suggestion of FAO's endorsement, and no use to promote a commercial enterprise or its products.

Changes made: wheat rows only; figures side by side in one row per country and year; yield turned from kilograms into tonnes per hectare; rounded to whole tonnes; share of the world's harvest worked out; world regions and country groups left out; years with neither a harvest nor a land figure left out.
