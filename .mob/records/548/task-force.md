# Card 548 task force (facilitator-written, one-shot continuity; deviation noted)

- Card: #548, Ready, top pull per Dispatch 2026-11-30 10:00 PT inbox entry (coach has no fallback until #548; pull next ahead of other work).
- Roles picked: developer (writes coach_fallback.py + wake-coach.ps1 wiring, test-first), architect (keeps the 21:22 PT exact-fix contract: B Claude step, C non-Claude LRU step, D never block), QA reviewer (non-author read-only review of the staged diff after green), product manager (acceptance sign-off against the card's 3 criteria).
- Roles left out: UX (no UI), security (no credential/network change beyond existing launchers), DevOps (CI unchanged), domain expert in the product language (compiler untouched).
- Domain-knowledge question: should a member with different domain knowledge join? No: the knowledge is the coach launcher, the picker and the seat launchers, all in-repo or in mob-crosscli launchers the architect reads.
- Deviation: this one-shot facilitator (muse) writes the red and green; independence is kept by a non-author QA review seat from the picker on a fresh probe before Done, and the fallback coach audit of the cycle. Formal D329 four-seat steps are card 556's trial, not this card's process.
- Cap: criterion 1, at most 1 cycle; criterion 2, at most 1 cycle; criterion 3, at most 1 cycle (D175, sum 3).
