# Smoke-test the actual compiled installer on a disposable Windows CI runner.
$ErrorActionPreference = 'Stop'
$installer = @(Get-ChildItem kurulum/cikti/BORU_Kurulum_*.exe)
if ($installer.Count -ne 1) { throw 'Expected exactly one installer' }
$root = Join-Path $env:RUNNER_TEMP "boru-install-test"
$install = Join-Path $root "app"
$env:BORU_VERI = Join-Path $root "user-data"
New-Item -ItemType Directory -Path $env:BORU_VERI -Force | Out-Null
$sentinel = Join-Path $env:BORU_VERI "keep.txt"
Set-Content -Path $sentinel -Value 'local data'
function Run-Setup([string[]]$extra = @()) {
  $arguments = @('/VERYSILENT', '/SUPPRESSMSGBOXES', '/NORESTART', "/DIR=`"$install`"", '/LANG=en') + $extra
  $process = Start-Process -FilePath $installer[0].FullName -ArgumentList $arguments -PassThru -Wait
  if ($process.ExitCode -ne 0) { throw "Setup exit $($process.ExitCode)" }
  if (-not (Test-Path (Join-Path $install 'BORU.exe'))) { throw 'Application was not installed' }
  foreach ($doc in @('LICENSE','PRIVACY.md','CODE_SIGNING.md')) {
    if (-not (Test-Path (Join-Path $install $doc))) { throw "Missing installed document: $doc" }
  }
}
function Check-Consent([string]$expected) {
  python -c "import geribildirim as g; assert g.izin() is $expected, 'Wrong installer consent'; assert g.izin() is $expected"
  if ($LASTEXITCODE -ne 0) { throw "Expected consent: $expected" }
}
try {
  Run-Setup
  Check-Consent 'False'
  Run-Setup -extra @('/TASKS=geribildirim')
  Check-Consent 'True'
  # Reinstall with default task selection; consent must be reset to off rather than silently carried over.
  Run-Setup
  Check-Consent 'False'
  if (-not (Test-Path $sentinel)) { throw 'User data was unexpectedly removed' }
  $uninstaller = Get-Item (Join-Path $install 'unins000.exe')
  $process = Start-Process -FilePath $uninstaller.FullName -ArgumentList '/VERYSILENT','/SUPPRESSMSGBOXES','/NORESTART' -PassThru -Wait
  if ($process.ExitCode -ne 0) { throw "Uninstall exit $($process.ExitCode)" }
  if (Test-Path (Join-Path $install 'BORU.exe')) { throw 'Application was not removed' }
  if (-not (Test-Path $sentinel)) { throw 'Uninstall unexpectedly removed local data' }
  Write-Host 'Installer opt-in, opt-out, upgrade, and uninstall smoke tests passed.'
} finally {
  Remove-Item Env:BORU_VERI -ErrorAction SilentlyContinue
}
