# Card 556 AC-346 no extra refactor

1035872 is the green for separate HEAD and origin/main reads in the fallback wake brief. No extra refactor of `read_git_refs`, `ref_clause` or `build_fallback_brief`: they are the minimum that makes the three AC-346 tests pass.

Live at the GREEN wake (line 388, 2026-12-01T00:22Z): wake-message.txt reported
`HEAD = 10358722a05404ed9d8c7ad28ac204327aaa25b8. origin/main = 95a6a178825207edd544de9bd1c833b53934279f.`
and did not write `HEAD = origin/main =`. The coach's 16:23 PT audit used those separate refs: HEAD 1035872, origin/main 95a6a17, GREEN unpushed until after the verdict.

Push of 1035872 through Git Bash `.mob/records/push/push_main.sh` followed that verdict.

The three RED tests were not weakened. The existing unaudited-cycle brief test still passes.

No files were edited during the line-388 wake.
