# Arguments intentionally match install.sh and the shared Python engine.
$ErrorActionPreference = 'Stop'
$installer = Join-Path $PSScriptRoot 'install.py'
$installerArgs = $args
# Prefer the active PATH/virtualenv Python, then fall back to the Windows launcher.
# A system may have several interpreters with different installed dependencies.
foreach ($pythonCommand in @('python', 'python3', 'py')) {
    if (-not (Get-Command $pythonCommand -ErrorAction SilentlyContinue)) { continue }
    $prefixArgs = @()
    if ($pythonCommand -eq 'py') { $prefixArgs = @('-3') }
    try {
        & $pythonCommand @prefixArgs -c 'import sys; assert sys.version_info >= (3, 10); import yaml' 2>$null | Out-Null
        $ready = $LASTEXITCODE -eq 0
    } catch { $ready = $false }
    if ($ready) {
        & $pythonCommand @prefixArgs $installer @installerArgs
        exit $LASTEXITCODE
    }
}
throw 'Python 3.10+ with PyYAML required. Use your active Python: python -m pip install -r scripts/requirements-dev.txt (or py -3 -m pip on Windows).'
