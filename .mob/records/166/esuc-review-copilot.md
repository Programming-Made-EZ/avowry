CHANGES

1. **BLOCKING** — `scripts/check-story-persona.py::check_card` — `required=False` makes `check_card` silently accept a live/refined-in-place Story with no ESUC lines. Change live Ready cards to require all four dimensions, while retaining the archive skip behavior only for `Done`, `SUPERSEDED`, and `WITHDRAWN`.

2. **BLOCKING** — `scripts/check-story-persona.py::check_card` and `scripts/board/new_card.py::check_draft` — Contract cards bypass `check_dimensions` entirely. A Ready or draft Contract can omit the Dimensions block or contain invalid answers and pass. Apply the ESUC check to every card, including Contracts, before shape-specific handling.

3. **BLOCKING** — `scripts/check-story-persona.py::DIMENSION_NEEDS` — Fixed mitigation forms are not fully enforced: Scope accepts `split into #12junk, later` and no second `#M`; Unknown accepts `spike #12junk` because its match is prefix-only. Require exact fixed shapes, at minimum two issue numbers separated by a comma for Scope and a single `#N` for Unknown. Add tests for wrong forms for every dimension.
