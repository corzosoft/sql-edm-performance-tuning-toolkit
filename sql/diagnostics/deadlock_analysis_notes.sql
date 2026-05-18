/*
Deadlock analysis notes:

1. Enable system_health extended event review:
   SELECT CAST(target_data AS XML)
   FROM sys.dm_xe_session_targets t
   JOIN sys.dm_xe_sessions s ON s.address = t.event_session_address
   WHERE s.name = 'system_health' AND t.target_name = 'ring_buffer';

2. Look for:
   - Resource order inversion between procedures.
   - Missing indexes causing wide update locks.
   - Long explicit transactions around validation or merge steps.
   - Foreign key checks without supporting indexes.

3. Common EDM batch mitigations:
   - Process entities in deterministic key order.
   - Keep transactions short.
   - Add indexes that support update and lookup predicates.
   - Avoid user interaction inside transaction windows.
   - Consider snapshot isolation after testing write-conflict behavior.
*/
