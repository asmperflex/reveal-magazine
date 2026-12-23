# Imports a batch of drafts into Reveal. Guide: docs/IMPORT-BAI.md
#   .\tools\import\import.ps1 -From 11 -To 30           a batch, ends with one pull request
#   .\tools\import\import.ps1 -From 11 -To 11 -Local    a trial of one piece, stays on this computer
# The same command again goes on where the batch stopped. Ctrl+C stops it.
param(
  [Parameter(Mandatory = $true)][int]$From,
  [Parameter(Mandatory = $true)][int]$To,
  [string]$Source = 'C:\Setup\Reveal\step5_ready_to_publish',
  [string]$Model = 'opus',
  [switch]$Local,
  [switch]$RetrySkipped
)
$env:PYTHONUTF8 = '1'
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
Set-Location (Join-Path $PSScriptRoot '..\..')
$list = @('tools/import/run.py', '--from', $From, '--to', $To, '--src', $Source, '--model', $Model)
if ($Local) { $list += '--local' }
if ($RetrySkipped) { $list += '--retry-skipped' }
& python @list
exit $LASTEXITCODE
