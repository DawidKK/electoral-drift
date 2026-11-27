# Graph Report - electoral-drift  (2026-11-22)

## Corpus Check
- Corpus is ~28,039 words - fits in a single context window. You may not need a graph.

## Summary
- 639 nodes · 1543 edges · 28 communities (21 shown, 7 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 118 edges (avg confidence: 0.93)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Health and region API
- Election API queries
- Ingestion CLI commands
- Sejm processed transformation
- Election results import
- DB base and canonical regions
- Socioeconomic data import
- Architecture rules and TDD
- Analytics API queries
- Political stability calculation
- BDL unemployment pipeline
- PKW raw-to-interim normalization
- Domain glossary
- Core database schema
- Sejm processed tests
- TERC mapping and ingestion rules
- API contract and data layers
- Local services and CLIs
- Stability analytics flow
- Canonical region mapping
- Package dependencies

## God Nodes (most connected - your core abstractions)
1. `RegionQueries` - 25 edges
2. `CONTEXT.md Domain Glossary` - 23 edges
3. `Database Schema` - 23 edges
4. `Base` - 20 edges
5. `import_election_results()` - 19 edges
6. `Region` - 18 edges
7. `ElectionQueries` - 17 edges
8. `create_app()` - 17 edges
9. `import_registered_unemployment_share()` - 17 edges
10. `transform_bdl_unemployment_interim_to_processed()` - 16 edges

## Surprising Connections (you probably didn't know these)
- `AnalyticsQueries` --uses--> `Region`  [INFERRED]
  apps/api/app/features/analytics/queries.py → packages/db/electoral_db/models.py
- `AnalyticsQueries` --uses--> `RegionPoliticalStability`  [INFERRED]
  apps/api/app/features/analytics/queries.py → packages/db/electoral_db/models.py
- `ElectionQueries` --uses--> `Committee`  [INFERRED]
  apps/api/app/features/elections/queries.py → packages/db/electoral_db/models.py
- `ElectionQueries` --uses--> `Election`  [INFERRED]
  apps/api/app/features/elections/queries.py → packages/db/electoral_db/models.py
- `ElectionQueries` --uses--> `ElectionResult`  [INFERRED]
  apps/api/app/features/elections/queries.py → packages/db/electoral_db/models.py

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **Sejm Election Ingestion Pipeline (raw -> interim -> processed -> core)** — readme_cli_transform_sejm_interim, readme_cli_transform_sejm_processed, readme_cli_import_regions, readme_cli_import_elections, docs_teryt_mapping_pkw_to_terc_strict_match, docs_database_schema_core_election_results [EXTRACTED 1.00]
- **Political Stability Classification Flow** — docs_database_schema_analytics_region_election_summary, docs_flow_calculate_region_stability, docs_database_schema_analytics_region_political_stability, docs_database_schema_stability_labels, readme_get_analytics_stability_ranking, readme_get_analytics_swing_counties [EXTRACTED 1.00]
- **GUS/BDL P2670 Unemployment Pipeline** — readme_cli_transform_bdl_unemployment_interim, readme_cli_transform_terc_regions, readme_cli_transform_bdl_unemployment_processed, readme_cli_import_bdl_unemployment, docs_database_schema_core_socioeconomic_observations, docs_ingestion_chelmiec_2018_exception [EXTRACTED 1.00]

## Communities (28 total, 7 thin omitted)

### Community 0 - "Health and region API"
Cohesion: 0.08
Nodes (21): health_check(), get_region_queries(), RegionQueries, get_region(), get_region_elections(), get_region_timeline(), get_regions(), RegionElectionRead (+13 more)

### Community 1 - "Election API queries"
Cohesion: 0.07
Nodes (17): get_election_queries(), ElectionQueries, get_election_results(), get_elections(), ElectionRead, ElectionResultRead, get_db_session(), FakeElectionQueries (+9 more)

### Community 2 - "Ingestion CLI commands"
Cohesion: 0.07
Nodes (26): import_bdl_unemployment_command(), import_elections_command(), import_regions_command(), transform_bdl_unemployment_interim_command(), transform_bdl_unemployment_processed_command(), transform_sejm_interim_command(), transform_sejm_processed_command(), transform_terc_regions_command() (+18 more)

### Community 3 - "Sejm processed transformation"
Cohesion: 0.10
Nodes (30): _apply_terc(), _build_processed_rows(), CommitteeMapping, _load_terc(), _load_totals(), _mapping(), MunicipalityTotals, _non_negative_int() (+22 more)

### Community 4 - "Election results import"
Cohesion: 0.09
Nodes (29): Committee, PoliticalBloc, _build_result(), ElectionResultImportSummary, ElectionResultInput, _get_existing_result(), _get_or_create_committee(), _get_or_create_election() (+21 more)

### Community 5 - "DB base and canonical regions"
Cohesion: 0.08
Nodes (22): Base, build_canonical_region_groups(), CanonicalRegionGroup, rebuild_canonical_regions(), rebuild_canonical_regions_command(), CanonicalRegion, DataSource, Election (+14 more)

### Community 6 - "Socioeconomic data import"
Cohesion: 0.09
Nodes (22): _get_or_create_source(), _get_or_create_variable(), import_registered_unemployment_share(), load_socioeconomic_observations_csv(), normalize_socioeconomic_observation(), _one_source_hash(), _require_columns(), _required_decimal() (+14 more)

### Community 7 - "Architecture rules and TDD"
Cohesion: 0.07
Nodes (10): Python API TDD OpenAI Agent Config, Python API TDD Skill, ADR 0001: Model Warsaw at Municipality Level, Domain Docs Guide, Issue Tracker: Local Markdown, .scratch/<feature> Issue Files, Wayfinding Map and Child Tickets, Triage Labels (+2 more)

### Community 8 - "Analytics API queries"
Cohesion: 0.12
Nodes (10): get_analytics_queries(), AnalyticsQueries, get_stability_ranking(), get_swing_counties(), RegionStabilityRead, FakeAnalyticsQueries, override_queries(), test_stability_endpoints_reject_an_invalid_limit() (+2 more)

### Community 9 - "Political stability calculation"
Cohesion: 0.11
Nodes (17): _average(), BlocResult, calculate_region_stability(), rebuild_region_political_stability(), _rounded(), _stability_label(), StabilityMetrics, rebuild_stability_command() (+9 more)

### Community 10 - "BDL unemployment pipeline"
Cohesion: 0.16
Nodes (20): test_required_schemas_exist_when_migrated(), BdlUnemploymentInterimSummary, BdlUnemploymentProcessedSummary, _percentage(), _require_columns(), transform_bdl_unemployment_interim_to_processed(), transform_bdl_unemployment_raw_to_interim(), _write_csv() (+12 more)

### Community 11 - "PKW raw-to-interim normalization"
Cohesion: 0.20
Nodes (19): _build_committee_rows(), _build_totals_row(), _is_special_pkw_region(), _optional_integer(), _read_and_normalize(), _required_integer(), _required_text(), SejmInterimSummary (+11 more)

### Community 12 - "Domain glossary"
Cohesion: 0.19
Nodes (20): CONTEXT.md Domain Glossary, Committee, Election, Election Result, Emerging-Shift Region, Fragmented or Local Region, Historical Region, PKW Municipality Code (+12 more)

### Community 13 - "Core database schema"
Cohesion: 0.27
Nodes (15): GET /elections/{election_id}/results, Database Schema, core.committees, core.data_sources, core.election_results, core.elections, core.political_blocs, core.regions (+7 more)

### Community 14 - "Sejm processed tests"
Cohesion: 0.56
Nodes (12): committee_row(), read_csv(), test_transform_creates_import_ready_results_and_latest_regions(), test_transform_normalizes_municipality_prefix_and_handles_zero_totals(), test_transform_rejects_committee_sum_different_from_valid_votes(), test_transform_rejects_municipality_missing_from_historical_terc(), test_transform_rejects_unknown_committee(), totals_row() (+4 more)

### Community 15 - "TERC mapping and ingestion rules"
Cohesion: 0.18
Nodes (6): Ingestion Documentation, GUS/BDL P2670 Indicator, Raw File SHA-256 Provenance, Committee Votes Equal Valid Votes Validation, TERYT and TERC Mapping, TERC Seventh Digit Unit Type

### Community 16 - "API contract and data layers"
Cohesion: 0.22
Nodes (9): API Contract, GET /elections, GET /health, GET /regions/{teryt_code}, GET /regions/{teryt_code}/elections, GET /regions/{teryt_code}/timeline, GET /regions, analytics.region_election_summary (+1 more)

### Community 17 - "Local services and CLIs"
Cohesion: 0.29
Nodes (9): PostgreSQL db Service (postgres:16), pgAdmin Service, electoral-import-bdl-unemployment CLI, electoral-import-regions CLI, electoral-transform-bdl-unemployment-interim CLI, electoral-transform-bdl-unemployment-processed CLI, electoral-transform-sejm-interim CLI, electoral-transform-sejm-processed CLI (+1 more)

### Community 18 - "Stability analytics flow"
Cohesion: 0.36
Nodes (8): analytics.region_political_stability, Application Flow Documentation, AnalyticsQueries (features/analytics/queries.py), calculate_region_stability() Batch, Request-Scoped DB Session (infrastructure/database.py), electoral-rebuild-stability CLI, GET /analytics/stability-ranking, GET /analytics/swing-counties

### Community 19 - "Canonical region mapping"
Cohesion: 0.83
Nodes (3): Canonical Region, core.canonical_regions, electoral-rebuild-canonical-regions CLI

### Community 20 - "Package dependencies"
Cohesion: 0.83
Nodes (4): electoral-api, electoral-db, electoral-drift, electoral-ingestion

## Knowledge Gaps
- **10 isolated node(s):** `Python API TDD OpenAI Agent Config`, `.scratch/<feature> Issue Files`, `Wayfinding Map and Child Tickets`, `Five Triage Roles (needs-triage, needs-info, ready-for-agent, ready-for-human, wontfix)`, `GET /health` (+5 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 176 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **7 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Region` connect `DB base and canonical regions` to `Health and region API`, `Election API queries`, `Ingestion CLI commands`, `Election results import`, `Socioeconomic data import`, `Analytics API queries`?**
  _High betweenness centrality (0.063) - this node is a cross-community bridge._
- **Are the 12 inferred relationships involving `RegionQueries` (e.g. with `RegionElectionRead` and `RegionRead`) actually correct?**
  _`RegionQueries` has 12 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Python API TDD OpenAI Agent Config`, `.scratch/<feature> Issue Files`, `Wayfinding Map and Child Tickets` to the rest of the system?**
  _10 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Health and region API` be split into smaller, more focused modules?**
  _Cohesion score 0.07787698412698413 - nodes in this community are weakly interconnected._
- **Why does `RegionQueries` connect `Health and region API` to `DB base and canonical regions`?**
  _High betweenness centrality (0.035) - this node is a cross-community bridge._
- **Should `Election API queries` be split into smaller, more focused modules?**
  _Cohesion score 0.06641604010025062 - nodes in this community are weakly interconnected._
- **Why does `import_regions()` connect `Ingestion CLI commands` to `Election results import`, `DB base and canonical regions`?**
  _High betweenness centrality (0.031) - this node is a cross-community bridge._