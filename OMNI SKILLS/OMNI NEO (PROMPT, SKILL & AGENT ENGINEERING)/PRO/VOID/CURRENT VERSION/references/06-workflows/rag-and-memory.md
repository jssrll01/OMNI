# Retrieval and memory

## Retrieval pipeline
Ingest, chunk by meaning with title and date metadata, index (keyword plus vector), retrieve, rerank, assemble, answer with citations, state gaps.

## Tune by failure
| Failure | Check |
|---|---|
| right file, wrong passage | chunk size and overlap |
| misses exact codes | add keyword search |
| outdated answer | version metadata and filters |
| leaks restricted text | access filter before retrieval |

Measure retrieval separately from answer quality.

## Memory
Keep task state apart from user memory. Store only useful facts, with source and date. Label inferences. A current instruction beats memory. Honor correction and deletion. Confirm critical facts before acting.

## Long-running work
Keep a progress file: goal, done, next, decisions, blockers. Read it first when resuming and verify it against real files.
