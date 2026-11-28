# Card 462 slice (written 2026-11-28T01:34:56Z from date -u)

Criteria (the card's three; see board/462-*.md):
1. A ranked item without a Card number: rerank.plan() places the cards and keeps that item's relative order, or stops with an error naming its issue number; never KeyError: None or ERROR: None.
2. The board read asks only for item id, issue number, Status, Rank and Card number, never the card bodies; a test fails if it asks for bodies.
3. A rate-limit failure exits non-zero naming the rate limit and writes no Rank; a dry run and an applied run print the same planned changes.

Cap: criterion 1, at most 2 cycles
Cap: criterion 2, at most 2 cycles
Cap: criterion 3, at most 2 cycles

Scope window: scripts/board/rerank.py and its tests under tests/ (new file tests/test_rerank_462.py). Not new_card.py, generate_archive.py or set_fields.py beyond what rerank.py imports. No real GitHub call in any test.

Merge and gate (D296): main is merged into card-462, the gate (dotnet build src/Avowry.Cli, then dotnet test Avowry.sln --filter "Status!=Pending", plus the board tests) runs on card-462's tip under the heavy lock, and main is fast-forwarded. No push (the hold stands).
