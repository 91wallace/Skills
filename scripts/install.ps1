# Arguments intentionally match install.sh and the shared Python engine.
$ErrorActionPreference = 'Stop'
$installer = Join-Path $PSScriptRoot 'install.py'
if (Get-Command py -ErrorAction SilentlyContinue) {
    & py -3 $installer @args
} elseif (Get-Command python3 -ErrorAction SilentlyContinue) {
    & python3 $installer @args
} elseif (Get-Command python -ErrorAction SilentlyContinue) {
    & python $installer @args
} else {
    throw 'Python 3.10+ required. Install Python, then retry.'
}
exit $LASTEXITCODE
