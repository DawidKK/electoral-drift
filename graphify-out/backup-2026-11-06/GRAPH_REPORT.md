# Graph Report - electoral-drift  (2026-11-06)

## Corpus Check
- Corpus is ~28,039 words - fits in a single context window. You may not need a graph.

## Summary
- 566 nodes · 1366 edges · 24 communities (15 shown, 9 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 85 edges (avg confidence: 0.93)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Database and canonical identities
- BDL transformations and commands
- HTTP routing and elections
- Analytics endpoints and tests
- Socioeconomic database import
- Territorial and electoral domain
- Region CSV database import
- Political stability calculation
- Region queries and timelines
- Sejm processed transformation
- PKW raw normalization
- Sejm processed validation tests
- Canonical region grouping
- Database schema migrations
- Development workflow and services
- Python package dependencies
- Issue tracking and triage

## God Nodes (most connected - your core abstractions)
1. `RegionQueries` - 25 edges
2. `Base` - 20 edges
3. `import_election_results()` - 19 edges
4. `Region` - 18 edges
5. `ElectionQueries` - 17 edges
6. `create_app()` - 17 edges
7. `import_registered_unemployment_share()` - 17 edges
8. `transform_bdl_unemployment_interim_to_processed()` - 16 edges
9. `RegionRead` - 15 edges
10. `transform_bdl_unemployment_raw_to_interim()` - 15 edges

## Surprising Connections (you probably didn't know these)
- `Chełmiec 2018 TERC exception` --semantically_similar_to--> `Canonical region`  [INFERRED] [semantically similar]
  docs/teryt_mapping.md → CONTEXT.md
- `AnalyticsQueries` --uses--> `Region`  [INFERRED]
  apps/api/app/features/analytics/queries.py → packages/db/electoral_db/models.py
- `AnalyticsQueries` --uses--> `RegionPoliticalStability`  [INFERRED]
  apps/api/app/features/analytics/queries.py → packages/db/electoral_db/models.py
- `ElectionQueries` --uses--> `Committee`  [INFERRED]
  apps/api/app/features/elections/queries.py → packages/db/electoral_db/models.py
- `ElectionQueries` --uses--> `Election`  [INFERRED]
  apps/api/app/features/elections/queries.py → packages/db/electoral_db/models.py

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **Municipality source and analytical identity** — context_historical_region, context_terc_identifier, context_canonical_region, docs_flow_canonical_batch [EXTRACTED 1.00]
- **P2670 historical validation flow** — docs_ingestion_p2670_pipeline, docs_ingestion_historical_terc_dictionary, docs_teryt_mapping_chelmiec_exception, docs_database_schema_core_socioeconomic_observations [EXTRACTED 1.00]
- **Political stability batch pipeline** — docs_database_schema_core_election_results, docs_database_schema_region_election_summary, docs_flow_stability_batch, docs_database_schema_region_political_stability [EXTRACTED 1.00]

## Communities (24 total, 9 thin omitted)

### Community 0 - "Database and canonical identities"
Cohesion: 0.06
Nodes (45): Base, rebuild_canonical_regions(), rebuild_canonical_regions_command(), CanonicalRegion, Committee, DataSource, Election, ElectionResult (+37 more)

### Community 1 - "BDL transformations and commands"
Cohesion: 0.07
Nodes (39): test_required_schemas_exist_when_migrated(), BdlUnemploymentInterimSummary, BdlUnemploymentProcessedSummary, _percentage(), _require_columns(), transform_bdl_unemployment_interim_to_processed(), transform_bdl_unemployment_raw_to_interim(), _write_csv() (+31 more)

### Community 2 - "HTTP routing and elections"
Cohesion: 0.06
Nodes (21): get_election_queries(), ElectionQueries, get_election_results(), get_elections(), ElectionRead, ElectionResultRead, health_check(), get_region_queries() (+13 more)

### Community 3 - "Analytics endpoints and tests"
Cohesion: 0.09
Nodes (18): get_analytics_queries(), AnalyticsQueries, get_stability_ranking(), get_swing_counties(), RegionStabilityRead, create_app(), FakeAnalyticsQueries, override_queries() (+10 more)

### Community 4 - "Socioeconomic database import"
Cohesion: 0.09
Nodes (22): _get_or_create_source(), _get_or_create_variable(), import_registered_unemployment_share(), load_socioeconomic_observations_csv(), normalize_socioeconomic_observation(), _one_source_hash(), _require_columns(), _required_decimal() (+14 more)

### Community 5 - "Territorial and electoral domain"
Cohesion: 0.08
Nodes (32): Canonical region, Committee, Election, Election result, Emerging-shift region, Historical region, PKW municipality code, Political bloc (+24 more)

### Community 6 - "Region CSV database import"
Cohesion: 0.11
Nodes (18): import_regions(), load_regions_csv(), normalize_region_row(), _optional_date(), _optional_text(), _region_matches(), RegionImportSummary, RegionInput (+10 more)

### Community 7 - "Political stability calculation"
Cohesion: 0.10
Nodes (18): _average(), BlocResult, calculate_region_stability(), rebuild_region_political_stability(), _rounded(), _stability_label(), StabilityMetrics, rebuild_stability_command() (+10 more)

### Community 8 - "Region queries and timelines"
Cohesion: 0.15
Nodes (7): RegionQueries, RegionElectionRead, RegionRead, RegionTimelineBlocRead, RegionTimelineElectionRead, RegionTimelineRead, FakeRegionQueries

### Community 9 - "Sejm processed transformation"
Cohesion: 0.16
Nodes (19): _apply_terc(), _build_processed_rows(), CommitteeMapping, _load_terc(), _load_totals(), _mapping(), MunicipalityTotals, _non_negative_int() (+11 more)

### Community 10 - "PKW raw normalization"
Cohesion: 0.20
Nodes (19): _build_committee_rows(), _build_totals_row(), _is_special_pkw_region(), _optional_integer(), _read_and_normalize(), _required_integer(), _required_text(), SejmInterimSummary (+11 more)

### Community 11 - "Sejm processed validation tests"
Cohesion: 0.56
Nodes (12): committee_row(), read_csv(), test_transform_creates_import_ready_results_and_latest_regions(), test_transform_normalizes_municipality_prefix_and_handles_zero_totals(), test_transform_rejects_committee_sum_different_from_valid_votes(), test_transform_rejects_municipality_missing_from_historical_terc(), test_transform_rejects_unknown_committee(), totals_row() (+4 more)

### Community 12 - "Canonical region grouping"
Cohesion: 0.27
Nodes (5): build_canonical_region_groups(), CanonicalRegionGroup, test_groups_historical_teryt_versions_and_uses_latest_name(), test_rejects_teryt_without_seven_digits(), test_uses_region_id_as_stable_tiebreaker_for_equal_latest_year()

### Community 14 - "Development workflow and services"
Cohesion: 0.33
Nodes (5): Python API TDD interface, Python API TDD, PostgreSQL Compose service, pgAdmin Compose service, Local development

### Community 15 - "Python package dependencies"
Cohesion: 0.83
Nodes (4): electoral-api, electoral-db, electoral-drift, electoral-ingestion

## Knowledge Gaps
- **6 isolated node(s):** `Python API TDD interface`, `Election`, `Registered unemployment working-age share`, `Local Markdown issues`, `Five triage roles` (+1 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 158 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **9 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Region` connect `Database and canonical identities` to `HTTP routing and elections`, `Analytics endpoints and tests`, `Socioeconomic database import`, `Region CSV database import`, `Region queries and timelines`?**
  _High betweenness centrality (0.080) - this node is a cross-community bridge._
- **Are the 12 inferred relationships involving `RegionQueries` (e.g. with `RegionElectionRead` and `RegionRead`) actually correct?**
  _`RegionQueries` has 12 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Python API TDD interface`, `Election`, `Registered unemployment working-age share` to the rest of the system?**
  _6 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Database and canonical identities` be split into smaller, more focused modules?**
  _Cohesion score 0.05617283950617284 - nodes in this community are weakly interconnected._
- **Why does `RegionQueries` connect `Region queries and timelines` to `Database and canonical identities`, `HTTP routing and elections`?**
  _High betweenness centrality (0.045) - this node is a cross-community bridge._
- **Should `BDL transformations and commands` be split into smaller, more focused modules?**
  _Cohesion score 0.06774774774774775 - nodes in this community are weakly interconnected._
- **Why does `import_regions()` connect `Region CSV database import` to `Database and canonical identities`, `BDL transformations and commands`, `Sejm processed transformation`?**
  _High betweenness centrality (0.039) - this node is a cross-community bridge._
## Run notes

Agent token usage was not exposed by the available agent tool. Token counters of 0 are placeholders; actual usage and monetary cost are unknown.

GRAPH HEALTH WARNING: 194 dangling-endpoint edges; 96 collapsed directed edges; 97 collapsed undirected edges
[graphify] MultiDiGraph edge-collapse diagnostic
input: <in-memory>
input_stage: provided JSON (normal graph.json is post-build)
effective_directed: <direct-call>
nodes: 543
unverified_code_nodes: 0
raw_edges: 1471
valid_candidate_edges: 1277
missing_endpoint_edges: 0
dangling_endpoint_edges: 194
external_reference_edges: 0
self_loop_edges: 0
exact_duplicate_edges: 0
directed_unique_endpoint_pairs: 1181
directed_same_endpoint_collapsed_edges: 96
undirected_unique_endpoint_pairs: 1180
undirected_same_endpoint_collapsed_edges: 97
same_endpoint_group_count: 90
relation_variant_groups: 88
source_file_variant_groups: 0
source_location_variant_groups: 0
context_variant_groups: 2
post_build_graph_type: Graph
post_build_edges: 1366
producer_suppression_sites: 12
producer_suppression_examples:
  - L1785 seen_ids arity=unknown
  - L2349 seen_ids arity=unknown
  - L2351 seen_doc_refs arity=unknown
  - L3018 seen_ids arity=unknown
  - L3165 seen_ids arity=unknown
  - L4175 seen_keys arity=unknown
  - L4361 seen_keys arity=unknown
  - L7505 seen_ids arity=unknown
examples:
  - apps_api_app_features_analytics_dependencies_get_analytics_queries -> apps_api_app_features_analytics_queries_analyticsqueries edges=3 relations=['calls', 'references', 'uses'] locations=['L10', 'L12', 'L15'] contexts=['', 'call', 'return_type']
  - apps_api_app_features_elections_dependencies_get_election_queries -> apps_api_app_features_elections_queries_electionqueries edges=3 relations=['calls', 'references', 'uses'] locations=['L10', 'L12', 'L17'] contexts=['', 'call', 'return_type']
  - apps_api_app_features_regions_dependencies_get_region_queries -> apps_api_app_features_regions_queries_regionqueries edges=3 relations=['calls', 'references', 'uses'] locations=['L10', 'L12', 'L16'] contexts=['', 'call', 'return_type']
  - packages_db_tests_test_stability_calculation_result -> packages_db_electoral_db_analytics_blocresult edges=3 relations=['calls', 'references', 'uses'] locations=['L12', 'L13'] contexts=['', 'call', 'return_type']
  - packages_ingestion_tests_test_election_ingestion_sample_row -> packages_ingestion_electoral_ingestion_elections_electionresultinput edges=3 relations=['calls', 'references', 'uses'] locations=['L43', 'L44'] contexts=['', 'call', 'return_type']
note: normal graph.json is post-build; raw producer loss must be measured earlier.

`graphify-out/` was written into the Git working tree and is not currently ignored. Outputs will appear in `git status`; ignore this directory or commit only outputs intended for sharing.
