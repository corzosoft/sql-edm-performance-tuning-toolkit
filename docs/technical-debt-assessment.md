# Technical Debt Assessment

## Categories

- SQL debt: cursors, scalar functions, non-sargable predicates, duplicate indexes, unused indexes.
- Operational debt: undocumented jobs, unclear ownership, manual restarts, weak alerting.
- Data debt: inconsistent identifiers, high exception rates, poor lineage.
- Migration debt: linked servers, cross-database references, unsupported features, outdated compatibility levels.

## Scoring

| Area | Low Risk | Medium Risk | High Risk |
| --- | --- | --- | --- |
| Batch SLA | >30% margin | 10-30% margin | Frequent breach |
| Query Store | Enabled and reviewed | Enabled, not reviewed | Disabled |
| Indexing | Evidence based | Some drift | Many missing/unused indexes |
| Jobs | Documented | Partially documented | Unknown ownership |
| Dependencies | Inventoried | Partially inventoried | Hidden cross-server dependencies |
