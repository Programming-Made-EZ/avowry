# wake-coach.ps1
# The only way to wake the Avowry independent coach. The facilitator must run this
# script, never a raw `claude --bg --resume`.
#
# Why: `claude --bg --resume <id>` on a still-running session always starts a copy
# and, unless these flags are repeated, the copy drops --add-dir and --settings and
# cannot read the repo or inbox or write this folder.
#
# This script always passes --add-dir, --settings, --model, --permission-mode and
# the name. If the resume forks a copy, it verifies the old process and stops only
# that one by PID, leaving exactly one live avowry-coach session.
#
# If the coach is already working, this script starts nothing (the coach re-reads
# cycles.jsonl before it goes idle). With -Wait, it then waits for the audit.
#
# The facilitator must always use -Wait, and must act on the printed verdict
# before going idle. That is the fix for the 2026-11-26 stall (idle at 10:04 PM PT
# before the 10:06 PM coach verdict).
#
# Usage (from any directory):
#   powershell -NoProfile -File %USERPROFILE%\.mob-coach\avowry\wake-coach.ps1 -Wait
# Optional: -MessageFile <path>  (default: wake-message.txt in this folder)
# Optional: -WaitMinutes <n>     (default 20)
#
# Exit codes:
#   0  audit covers the latest cycles.jsonl line, and no FAIL is open
#   1  audit covers the latest line, but at least one FAIL is open (stop the line)
#   2  session count is not exactly one, or the audit could not be read
#   3  -Wait timed out before an audit covered the latest cycles.jsonl line

[CmdletBinding()]
param(
  [string]$MessageFile,
  [switch]$Wait,
  [int]$WaitMinutes = 20
)

$ErrorActionPreference = 'Continue'
$launchOut = ''
$CoachDir = Split-Path -Parent $MyInvocation.MyCommand.Path
if (-not $CoachDir) { $CoachDir = Join-Path $env:USERPROFILE '.mob-coach\avowry' }

$Settings    = Join-Path $CoachDir 'coach-settings.json'
$SessionFile = Join-Path $CoachDir 'SESSION.txt'
$CyclesFile  = Join-Path $CoachDir 'cycles.jsonl'
$StateFile   = Join-Path $CoachDir 'state.json'
$LatestFile  = Join-Path $CoachDir 'latest.md'
$FindingsFile= Join-Path $CoachDir 'findings.json'
$AuditsFile  = Join-Path $CoachDir 'audits.jsonl'
if (-not $MessageFile) { $MessageFile = Join-Path $CoachDir 'wake-message.txt' }

function Get-SessionIdFromFile {
  if (-not (Test-Path -LiteralPath $SessionFile)) { return $null }
  $t = Get-Content -LiteralPath $SessionFile -Raw
  if ($t -match '(?m)^session_id:\s*(\S+)') { return $Matches[1] }
  return $null
}

function Get-AvowryCoaches {
  $raw = claude agents --json 2>&1 | Out-String
  $start = $raw.IndexOf('[')
  if ($start -lt 0) { return @() }
  $j = $raw.Substring($start) | ConvertFrom-Json
  @($j | Where-Object {
    $cwd = [string]$_.cwd
    $name = [string]$_.name
    $name -eq 'avowry-coach' -or
      $cwd -match '[\\/]\.mob-coach[\\/]avowry$'
  })
}

function Get-ProcessCommand([int]$ProcId) {
  $p = Get-CimInstance Win32_Process -Filter "ProcessId=$ProcId" -ErrorAction SilentlyContinue
  if ($p) { return $p.CommandLine } else { return $null }
}

function Get-CycleState {
  $lines = @()
  if (Test-Path -LiteralPath $CyclesFile) {
    $lines = @(Get-Content -LiteralPath $CyclesFile | Where-Object { $_.Trim() -ne '' })
  }
  $lastId = $null
  $lastSha = $null
  $lastTs = $null
  if ($lines.Count -gt 0) {
    try {
      $o = $lines[-1] | ConvertFrom-Json
      $lastId = [string]$o.cycle_id
      $lastSha = [string]$o.sha
      $lastTs = [string]$o.ts
    } catch { }
  }
  $auditedLine = 0
  $auditUtc = $null
  if (Test-Path -LiteralPath $StateFile) {
    try {
      $st = Get-Content -LiteralPath $StateFile -Raw | ConvertFrom-Json
      $auditedLine = [int]$st.last_audited_line
      $auditUtc = [string]$st.last_audit_utc
    } catch { }
  }
  $latestText = ''
  if (Test-Path -LiteralPath $LatestFile) {
    $latestText = Get-Content -LiteralPath $LatestFile -Raw
  }
  $covers = $false
  if ($lines.Count -eq 0) {
    $covers = $true
  } elseif ($auditedLine -ge $lines.Count -and $lastId) {
    $covers = $latestText -match [regex]::Escape($lastId)
    if (-not $covers -and $lastSha -and $lastSha.Length -ge 7) {
      $covers = $latestText -match [regex]::Escape($lastSha.Substring(0, 7))
    }
  }
  [pscustomobject]@{
    CycleCount   = $lines.Count
    LastCycleId  = $lastId
    LastSha      = $lastSha
    LastTs       = $lastTs
    AuditedLine  = $auditedLine
    AuditUtc     = $auditUtc
    LatestText   = $latestText
    CoversLatest = $covers
  }
}

function Get-VerdictInfo {
  $verdict = 'UNKNOWN'
  $latest = ''
  if (Test-Path -LiteralPath $LatestFile) {
    $latest = Get-Content -LiteralPath $LatestFile -Raw
    if ($latest -match '(?m)^#\s*avowry-coach latest:\s*(\w+)') { $verdict = $Matches[1].ToUpper() }
  }
  $failIds = @()
  $warnIds = @()
  if (Test-Path -LiteralPath $FindingsFile) {
    try {
      $rows = Get-Content -LiteralPath $FindingsFile -Raw | ConvertFrom-Json
      foreach ($r in @($rows)) {
        if ([string]$r.status -ne 'open') { continue }
        $id = [string]$r.id
        $v = [string]$r.verdict
        if ($v -eq 'FAIL') { $failIds += $id }
        elseif ($v -eq 'WARN') { $warnIds += $id }
      }
    } catch { }
  }
  if ($failIds.Count -gt 0) { $verdict = 'FAIL' }
  [pscustomobject]@{
    Verdict = $verdict
    FailIds = $failIds
    WarnIds = $warnIds
    Latest  = $latest
  }
}

function Write-Verdict {
  param($Cycle, $Info)
  $fail = if ($Info.FailIds.Count -gt 0) { $Info.FailIds -join ',' } else { 'none' }
  $warn = if ($Info.WarnIds.Count -gt 0) { $Info.WarnIds -join ',' } else { 'none' }
  Write-Output ("COACH VERDICT {0}" -f $Info.Verdict)
  Write-Output ("cycle {0} ({1}) last_audited_line={2} cycles={3} audit_utc={4}" -f $Cycle.LastCycleId, $Cycle.LastSha, $Cycle.AuditedLine, $Cycle.CycleCount, $Cycle.AuditUtc)
  Write-Output ("open-FAILs={0}" -f $fail)
  Write-Output ("open-WARNs={0}" -f $warn)
}

function Wait-ForAudit {
  param($Minutes, $NeedNewerThan, [int]$PriorAuditedLine, [bool]$PriorCovers)
  $deadline = (Get-Date).AddMinutes($Minutes)
  $interval = 15
  while ((Get-Date) -lt $deadline) {
    $c = Get-CycleState
    if ($c.CoversLatest) {
      # A later last_audit_utc is sufficient, but not required. The coach has used
      # estimated stamps that can go backwards (e.g. 10:09Z then 10:07Z), so also
      # treat as done when last_audited_line moved forward, or when the latest
      # cycle was not covered when this wait started and now is.
      $fresh = -not $PriorCovers
      if ($c.AuditedLine -gt $PriorAuditedLine) { $fresh = $true }
      if ($NeedNewerThan -and $c.AuditUtc) {
        try { if (([datetime]$c.AuditUtc).ToUniversalTime() -gt $NeedNewerThan) { $fresh = $true } } catch { }
      }
      if ($fresh) { return $c }
    }
    Start-Sleep -Seconds $interval
  }
  return $null
}

# --- card 548 fallback: a Claude limit never blocks the wake (D330 (b)) ---
# Account-wide limits (5-hour, weekly) go straight to the LRU non-Claude coach in
# scripts/coach/coach_fallback.py; a model-specific limit tries claude-sonnet-5-5 first
# (handled at the launch site below). Exit 3 from the fallback means "no coach could
# run, reason stated" and is not a FAIL. Blocked Claude copies are stopped by PID by
# the existing keep-one logic below, never by name.
function Invoke-CoachFallback {
  param([string]$ClaudeOutput)
  $repo = Join-Path (Join-Path $env:USERPROFILE 'projects') 'phrase-lang'
  $fb = Join-Path $repo 'scripts\coach\coach_fallback.py'
  if (-not (Test-Path -LiteralPath $fb)) {
    Write-Output 'coach fallback: coach_fallback.py not found; no coach could run (not a FAIL)'
    exit 3
  }
  Write-Output 'coach fallback: Claude coach unavailable; trying the least-recently-used non-Claude coach under a hard timeout...'
  Push-Location $repo
  try {
    & python $fb --repo $repo --coach-dir $CoachDir --timeout 900 --claude-output $ClaudeOutput
    $rc = $LASTEXITCODE
  } finally {
    Pop-Location
  }
  if ($rc -ne 0) { Write-Output "coach fallback: no fallback coach ran (exit $rc, not a FAIL)" }
  exit $rc
}

# --- already-audited short circuit for -Wait (no wake; used to test read-only too) ---
$before = Get-CycleState
$busy = @((Get-AvowryCoaches) | Where-Object { $_.status -eq 'busy' })
if ($Wait -and $before.CoversLatest -and $busy.Count -eq 0) {
  Write-Output ("already audited (last_audited_line={0}, cycles={1}, cycle_id={2}); not waking." -f $before.AuditedLine, $before.CycleCount, $before.LastCycleId)
  $info = Get-VerdictInfo
  Write-Verdict $before $info
  if ($info.FailIds.Count -gt 0 -or $info.Verdict -eq 'FAIL') { exit 1 }
  if ($info.Verdict -eq 'UNKNOWN') { exit 2 }
  exit 0
}

$coaches = @(Get-AvowryCoaches)
$busy = @($coaches | Where-Object { $_.status -eq 'busy' })
$didWake = $false
if ($busy.Count -gt 0) {
  Write-Output ("coach already working (id={0} pid={1}); not starting a copy. It will re-read cycles.jsonl before it goes idle." -f $busy[0].id, $busy[0].pid)
} else {
  if (-not (Test-Path -LiteralPath $MessageFile)) { throw "Message file not found: $MessageFile" }
  if (-not (Test-Path -LiteralPath $Settings)) { throw "Settings file not found: $Settings" }
  $msg = Get-Content -LiteralPath $MessageFile -Raw

  $projects = Join-Path $env:USERPROFILE 'projects'
  $inbox    = Join-Path $env:USERPROFILE '.mob-inbox'
  $locks    = Join-Path $env:USERPROFILE '.mob-locks'
  $model    = 'claude-opus-5-5'

  $resumeId = Get-SessionIdFromFile
  if (-not $resumeId -and $coaches.Count -gt 0) { $resumeId = $coaches[0].sessionId }

  $old = @($coaches | ForEach-Object {
    [pscustomobject]@{ Pid = [int]$_.pid; Id = [string]$_.id; SessionId = [string]$_.sessionId }
  })

  Set-Location $CoachDir
  # claude writes a started-a-copy note to stderr when the session is still running; ErrorAction Continue is required so that does not abort this script.
  $launchOut = $null
  if ($resumeId) {
    $launchOut = claude --bg --resume $resumeId -n avowry-coach --model $model --permission-mode dontAsk --settings $Settings --add-dir $projects --add-dir $inbox --add-dir $locks -- $msg 2>&1 | Out-String
  } else {
    $launchOut = claude --bg -n avowry-coach --model $model --permission-mode dontAsk --settings $Settings --add-dir $projects --add-dir $inbox --add-dir $locks -- $msg 2>&1 | Out-String
  }
  Write-Output $launchOut.Trim()
  $didWake = $true

  # Card 548, criterion 2: a model-specific limit (not 5-hour/weekly) tries sonnet first.
  if ($launchOut -match 'model limit|model-specific|model specific' -and $launchOut -notmatch '5-hour|5 hour|weekly') {
    Write-Output 'coach fallback: model-specific Claude limit; trying claude-sonnet-5-5 first...'
    $sonnetOut = claude --bg -n avowry-coach --model 'claude-sonnet-5-5' --permission-mode dontAsk --settings $Settings --add-dir $projects --add-dir $inbox --add-dir $locks -- $msg 2>&1 | Out-String
    Write-Output $sonnetOut.Trim()
    if ($sonnetOut -match 'limit|blocked') { Invoke-CoachFallback -ClaudeOutput $sonnetOut }
    $launchOut = $sonnetOut
  }
  # Card 548, criteria 1 and 3: an account-wide limit or a blocked launch never waits.
  if ($launchOut -match 'hit your .*limit|weekly limit|5-hour|5 hour') { Invoke-CoachFallback -ClaudeOutput $launchOut }

  Start-Sleep -Seconds 8
  $after = @(Get-AvowryCoaches)
  if ($after.Count -eq 0) { Invoke-CoachFallback -ClaudeOutput $launchOut }

  $keep = $null
  $newOnes = @($after | Where-Object { $old.Pid -notcontains [int]$_.pid })
  if ($newOnes.Count -gt 0) { $keep = $newOnes[0] }
  elseif ($after.Count -eq 1) { $keep = $after[0] }
  else { $keep = ($after | Where-Object { $_.status -eq 'busy' -or [string]$_.state -eq 'working' } | Select-Object -First 1) }
  if (-not $keep) { $keep = $after[0] }

  $keepPid = [int]$keep.pid
  foreach ($c in $after) {
    $procId = [int]$c.pid
    if ($procId -eq $keepPid) { continue }
    $cmd = Get-ProcessCommand $procId
    $sid = [string]$c.sessionId
    $short = [string]$c.id
    $isCoach = $cmd -and (
      $cmd -match [regex]::Escape($sid) -or
      ($short -and $cmd -match [regex]::Escape($short))
    )
    $isOurs = $isCoach -and ($cmd -match 'avowry-coach|\.mob-coach\\avowry|mob-coach/avowry')
    $isOther = $cmd -and ($cmd -match 'BaccaratSim|baccaratsim')
    if ($isOurs -and -not $isOther) {
      Write-Output ("stopping old coach {0} (pid {1})" -f $short, $procId)
      claude stop $short 2>&1 | Out-String | Write-Output
      Start-Sleep -Seconds 2
      if (Get-CimInstance Win32_Process -Filter "ProcessId=$procId" -ErrorAction SilentlyContinue) {
        Write-Output ("WARNING: pid {0} still present after claude stop {1}" -f $procId, $short)
      }
    } else {
      Write-Output ("NOT stopping pid {0}: command line did not verify as an Avowry coach copy" -f $procId)
    }
  }

  $final = @(Get-AvowryCoaches)
  Write-Output ("live avowry-coach sessions: {0}" -f $final.Count)
  foreach ($c in $final) {
    Write-Output ("  pid={0} id={1} sid={2} status={3} state={4}" -f $c.pid, $c.id, $c.sessionId, $c.status, $c.state)
  }
  if ($final.Count -ne 1) {
    Write-Output 'WARNING: expected exactly one live avowry-coach session'
    if (-not $Wait) { exit 2 }
  } else {
    $sid = [string]$final[0].sessionId
    $short = [string]$final[0].id
    $pidKeep = [int]$final[0].pid
    if (Test-Path -LiteralPath $SessionFile) {
      $t = Get-Content -LiteralPath $SessionFile -Raw
      $t2 = [regex]::Replace($t, '(?m)^session_id:\s*\S+', "session_id: $sid")
      $t2 = [regex]::Replace($t2, '(?m)^short_id:\s*\S+', "short_id: $short")
      if ($t2 -ne $t) {
        [IO.File]::WriteAllText($SessionFile, $t2, (New-Object System.Text.UTF8Encoding $false))
      }
    }
    Write-Output ("woke avowry-coach {0} (pid {1})" -f $short, $pidKeep)
  }
}

# Card 548: a live Claude copy can start already blocked on the weekly window with no
# 'limit' text in the launch stdout. Do not wait out the 20-minute -Wait; go to fallback.
$liveNow = @(Get-AvowryCoaches)
if ($liveNow.Count -gt 0) {
  $st = [string]$liveNow[0].state
  $stat = [string]$liveNow[0].status
  if ($st -eq 'blocked' -or $stat -eq 'blocked') {
    Write-Output ("coach fallback: live Claude coach is blocked (state={0} status={1}); going to the non-Claude fallback" -f $st, $stat)
    $blockedId = [string]$liveNow[0].id
    if ($blockedId) {
      Write-Output ("coach fallback: stopping blocked Claude copy {0} by id" -f $blockedId)
      claude stop $blockedId 2>&1 | Out-String | ForEach-Object { Write-Output $_.TrimEnd() }
    }
    Invoke-CoachFallback -ClaudeOutput (($launchOut + "`nblocked"))
  }
}

if (-not $Wait) { exit 0 }

$needNewer = $null
if ($didWake -or $busy.Count -gt 0) {
  if ($before.AuditUtc) {
    try { $needNewer = ([datetime]$before.AuditUtc).ToUniversalTime() } catch { }
  }
  if (-not $needNewer) { $needNewer = [datetime]::UtcNow.AddSeconds(-5) }
}
Write-Output ("waiting up to {0} minutes for an audit of cycle {1}..." -f $WaitMinutes, $before.LastCycleId)
$done = Wait-ForAudit -Minutes $WaitMinutes -NeedNewerThan $needNewer -PriorAuditedLine $before.AuditedLine -PriorCovers ([bool]$before.CoversLatest)
if (-not $done) {
  $now = Get-CycleState
  $info = Get-VerdictInfo
  Write-Output ("TIMEOUT: no audit of the latest cycles.jsonl line ({0}) within {1} minutes (last_audited_line={2}, cycles={3})." -f $now.LastCycleId, $WaitMinutes, $now.AuditedLine, $now.CycleCount)
  Write-Verdict $now $info
  exit 3
}
$info = Get-VerdictInfo
Write-Verdict $done $info
if ($info.FailIds.Count -gt 0 -or $info.Verdict -eq 'FAIL') { exit 1 }
if ($info.Verdict -eq 'UNKNOWN') { exit 2 }
exit 0
