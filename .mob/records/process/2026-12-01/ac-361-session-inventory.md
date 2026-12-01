# AC-361 independently captured session inventory
captured_at: 2026-12-01T04:22:18Z
Commands run at capture time (stdout recorded below):
1. `claude agents --json`
2. Win32_Process snapshot filtered to Avowry writer CLIs (`grok.exe`, `cursor-agent`, `muse`, `codex_nostore`/`codex_stdin_adapter`, Copilot `npm-loader`, `claude --bg/--resume`, command lines citing `phrase-lang`, `wt-556`, `facilitator-grok-`, `mob-coach\avowry`). Desktop Electron apps (Claude.exe, Grok Bot, copilotapp) and baccaratsim session `e3d2e3eb` (named out of scope in COACH-BRIEF) are omitted from this filter.
3. `git worktree list --porcelain`
Account paths rewritten by `home_paths.scrub_capture` before this file was written.

## 1. `claude agents --json`
exit: 0
stdout:
```
[]
```
Reading: empty array. No Claude Code agent session is running. The Avowry facilitator is grok, not Claude (weekly limit until Dec 1 10 PM PT). COACH-BRIEF [one-writer] names `claude agents --json`; that command's live output is this empty array.

## 2. Avowry writer-CLI processes (pid|ppid|name|cmd[:400])
exit: 0
```
33656|35028|grok.exe|C:\Users\<user>\.grok\bin\grok.exe whoami
41676|42604|grok.exe|C:\Users\<user>\.grok\bin\grok.exe status
35856|36900|grok.exe|C:\Users\<user>\.grok\bin\grok.exe whoami
1124|45596|grok.exe|C:\Users\<user>\.grok\bin\grok.exe status
53272|49668|powershell.exe|"C:\WINDOWS\System32\WindowsPowerShell\v1.0\powershell.exe" -NoProfile -ExecutionPolicy Bypass -File C:\Users\<user>\.mob-dispatch\facilitator-grok-2026-11-30-1750-launch.ps1 
36940|53272|cmd.exe|C:\WINDOWS\system32\cmd.exe /c ""C:\Users\<user>\nodejs20\grok.CMD" --prompt-file C:\Users\<user>\.mob-dispatch\facilitator-grok-2026-11-30-1750-brief.md -m grok-4.6 --always-approve --deny "Bash(rm -rf *)" --deny "Bash(rm -r *)" --deny "Bash(Remove-Item *-Recurse*)" --deny "Bash(remove-item *-recurse*)" --deny "Bash(rmdir /s *)" --deny "Bash(rmdir /S *)" --deny "Bash(del /s *)" --deny "Bash(del /S ...
27076|36940|node.exe|"C:\Users\<user>\nodejs20\\node.exe"   "C:\Users\<user>\nodejs20\\node_modules\@xai-official\grok\bin\grok" --prompt-file C:\Users\<user>\.mob-dispatch\facilitator-grok-2026-11-30-1750-brief.md -m grok-4.6 --always-approve --deny "Bash(rm -rf *)" --deny "Bash(rm -r *)" --deny "Bash(Remove-Item *-Recurse*)" --deny "Bash(remove-item *-recurse*)" --deny "Bash(rmdir /s *)" --deny "Bash(rmdir /S *)" --den...
45812|27076|grok.exe|C:\Users\<user>\.grok\bin\grok.exe --prompt-file C:\Users\<user>\.mob-dispatch\facilitator-grok-2026-11-30-1750-brief.md -m grok-4.6 --always-approve --deny "Bash(rm -rf *)" --deny "Bash(rm -r *)" --deny "Bash(Remove-Item *-Recurse*)" --deny "Bash(remove-item *-recurse*)" --deny "Bash(rmdir /s *)" --deny "Bash(rmdir /S *)" --deny "Bash(del /s *)" --deny "Bash(del /S *)" --deny "Bash(rm -fr *)" --den...
12460|56736|powershell.exe|powershell -NoProfile -Command "
Get-CimInstance Win32_Process | Where-Object { $_.CommandLine } | ForEach-Object {
  $cmd = $_.CommandLine
  $keep = $false
  if ($cmd -match 'facilitator-grok-|phrase-lang|wt-556|mob-coach\\avowry|mob-crosscli\\(grok_write|cursor_reply|cursor_write|muse_write)|codex_nostore|codex_stdin_adapter|@github\\copilot\\npm-loader|claude --bg|claude --resume|avowry-coach')...
```
Reading: one grok writer whose command line names `facilitator-grok-2026-11-30-1750-brief.md` (pid tree powershell -> grok.CMD -> node -> grok.exe). Other grok.exe rows if present are `whoami`/`status` probes, not repository writers. No cursor-agent, muse, copilot npm-loader, or codex_nostore command line cites `phrase-lang` or `wt-*`.

## 3. `git worktree list --porcelain`
exit: 0
```
worktree C:/Users/<user>/projects/phrase-lang
HEAD 5d8af61f56a2e7be627496b82e94f02401cf9b59
branch refs/heads/main

worktree C:/Users/<user>/projects/wt-162
HEAD 1a9791df24dc56e6f43eaab337ec0fa4287ef0c9
branch refs/heads/card-162-green2

worktree C:/Users/<user>/projects/wt-162-green1
HEAD 1bcae823941d5e09b0f01b829b314f10eee29252
branch refs/heads/card-162-green1

worktree C:/Users/<user>/projects/wt-162-red
HEAD bf723c252de281477656dd77f6b9f023ecc5652d
branch refs/heads/card-162-red

worktree C:/Users/<user>/projects/wt-165
HEAD 465c0577f13096d20849db1d4e4590c06f8c2c7c
branch refs/heads/card-165

worktree C:/Users/<user>/projects/wt-166
HEAD ee5416d2479997c834cdb34d49e34fb679e7c112
branch refs/heads/card-166

worktree C:/Users/<user>/projects/wt-169
HEAD 2041bb08edf3acc9b82acf1031bb743992bda829
branch refs/heads/card-169

worktree C:/Users/<user>/projects/wt-171
HEAD d8bf1add1a10457a4630d5a3762984ff163e0d30
branch refs/heads/card-171

worktree C:/Users/<user>/projects/wt-172
HEAD 76c14e19937356db274d85665cfcad2e9f344069
branch refs/heads/card-172

worktree C:/Users/<user>/projects/wt-201
HEAD 3296d7fb3c352a9b485b7e5072b6ed7376f76b1d
branch refs/heads/card-201

worktree C:/Users/<user>/projects/wt-367
HEAD 19285aba6c5c4b2e3aaf575691d222e82d6cd504
branch refs/heads/card-367

worktree C:/Users/<user>/projects/wt-422
HEAD 34eacd9d3500b69556bf1d7d0552729e81e62b5c
branch refs/heads/card-422

worktree C:/Users/<user>/projects/wt-430
HEAD 1bfc90e1e7f65b69c70e19919c3710c1e2650232
branch refs/heads/card-430

worktree C:/Users/<user>/projects/wt-435-green
HEAD 547538f1b47b16d39326624cd40059b4aafcf2ce
branch refs/heads/card-435-green

worktree C:/Users/<user>/projects/wt-435-red
HEAD 359114e130e9004f383c561b40fbb4206ad1d0ba
branch refs/heads/card-435-red

worktree C:/Users/<user>/projects/wt-435-rework
HEAD f7bdd61e57977d86c5f1171a571bc0747835a4e7
branch refs/heads/card-435-rework

worktree C:/Users/<user>/projects/wt-439
HEAD d394537dff56ff4c5ba43017e4131cb7ca51f47b
branch refs/heads/card-439

worktree C:/Users/<user>/projects/wt-441
HEAD aaa5dd4debc52465b3e904fc751cd357a5740287
branch refs/heads/card-441

worktree C:/Users/<user>/projects/wt-462
HEAD 35823d16b9e164e993c77072ecf7a01059e4aa09
branch refs/heads/card-462

worktree C:/Users/<user>/projects/wt-463
HEAD a84144def84cfe6f3e2335510632a1f3163db320
branch refs/heads/card-463

worktree C:/Users/<user>/projects/wt-464
HEAD 334d38aaf54766c3255d877adc2b7b082a569c6f
branch refs/heads/card-464

worktree C:/Users/<user>/projects/wt-466
HEAD ea2cd63ad7548265fe00ec6d184c5535a77110a4
branch refs/heads/card-466

worktree C:/Users/<user>/projects/wt-467
HEAD f04760df55bcb5b1940ad024560c183806750e2c
branch refs/heads/card-467

worktree C:/Users/<user>/projects/wt-536
HEAD b1281ef1be4e812020885e82f36c74a2afbdc8d5
branch refs/heads/card-536

worktree C:/Users/<user>/projects/wt-556-blue1
HEAD 19a2209418908e8ece11049f6e8085b5f929556d
branch refs/heads/card-556-blue1

worktree C:/Users/<user>/projects/wt-556-fix3
HEAD 2e7475135199f1f23891b687c7e6683c219b9d33
branch refs/heads/card-556-fix3

```
Reading: main checkout `~/projects/phrase-lang` at HEAD `5d8af61`. Linked `wt-*` worktrees exist from earlier cards; none has a writer CLI in section 2.

## 4. seat-use match (committed `.mob/records/seat-use.jsonl`)
- facilitator launch: context `ctx-fac-grok-20261130-1750` ts `2026-12-01T01:51:42Z` role `facilitator`
- facilitator outcome: `none (still in seat)`
- launch rows without a later outcome:
  - `ctx-fac-grok-20261130-1750` seat=grok role=facilitator launch_ts=2026-12-01T01:51:42Z (this session; matches section 2 grok.exe `--prompt-file ...facilitator-grok-2026-11-30-1750-brief.md`)
  - leftover `decider-*` voter launches from 2026-11-07..2026-11-16 with no outcome rows and no live process in section 2 (not concurrent Avowry writers)
- No other 2026-12-01 launch row lacks an outcome except this facilitator.
