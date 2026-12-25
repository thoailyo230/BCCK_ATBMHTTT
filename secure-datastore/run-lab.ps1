param([ValidateSet('prepare','test','coverage','demo','experiment','summary','verify')][string]$Task='test')
$ErrorActionPreference='Stop'
Set-Location $PSScriptRoot
if ($Task -eq 'prepare') { $Task='prepare:data' }
& npm run $Task
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
