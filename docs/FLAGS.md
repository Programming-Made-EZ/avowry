# Feature flags

A flag is a named default-off feature (D136). The CLI reads `AVOWRY_FEATURES` (a comma list) or `--enable NAME` through one `FeatureFlags` class. Incomplete user-visible behaviour ships behind a flag or stays unreachable.

| name | owner card | off means | removal |
| --- | --- | --- | --- |
| link-in-the-map | 166 | generated C# still carries `[Avow]` / `AvowAttribute`; the source map has no `template` field; generated comments still name the `.avowry` file and copy step text | when card 166 is Done and the map link is the live behaviour |
