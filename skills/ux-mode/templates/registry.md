# registry: <product>

> Keep this in the registry at the DS definition location (AGENTS declaration). The project sets the file format (default `registry.json`); if it has existing IDs or a format, map to them. Always rewrite it to the current state.

## Items

| id | name | status | contract_ref | canon | uses | used_in | since | changelog_ref |
|---|---|---|---|---|---|---|---|---|
| <id> | <name> | <`active` or `deprecated`> | <contract path> | <surface: implementation path> | <for a composite, the ids of the shared components it uses inside; otherwise blank> | <screen_ids that use it directly> | <DS version it was added in> | <DS decision log entry> |
