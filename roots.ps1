param([switch]$Extended)
$ErrorActionPreference = 'Stop'
Push-Location $PSScriptRoot
try {
    Add-Type -Path './OddStarTarget.cs','./CircularCoefficient.cs' -CompilerOptions '/optimize'
    $sample = Join-Path $PSScriptRoot 'replayed-roots.txt'
    [CircularCoefficient]::Samples($sample)
    if (Compare-Object (Get-Content 'roots.txt') (Get-Content $sample)) {
        throw 'Regenerated fixture differs'
    }
    python verify_circular_determinant.py $sample
    if ($LASTEXITCODE -ne 0) { throw 'Coefficient comparison failed' }
    foreach ($n in 2,3,5,6,8,9,11) { [CircularCoefficient]::Run($n) }
    if ($Extended) { [CircularCoefficient]::Run(14) }
}
finally { Pop-Location }
