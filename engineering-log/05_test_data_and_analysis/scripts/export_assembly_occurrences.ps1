# Lists the top-level occurrences of FullBoatAssembly.iam with their bounding boxes, and the
# overall robot envelope excluding game-element models (MARLIN Beacon). Read-only; closes without saving.
# Run with Inventor closed:
#   powershell -ExecutionPolicy Bypass -File 05_test_data_and_analysis\scripts\export_assembly_occurrences.ps1
# Output: 05_test_data_and_analysis\derived\cad_assembly_occurrences.csv (mm, assembly coordinates)

$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..")).Path
$asm = Join-Path $root "CAD files\FullBoatAssembly.iam"
$csvPath = Join-Path $root "05_test_data_and_analysis\derived\cad_assembly_occurrences.csv"

$before = @(Get-Process Inventor -ErrorAction SilentlyContinue | ForEach-Object Id)
if ($before.Count -gt 0) { throw "Close Inventor first so this script runs in its own instance." }
$app = [Activator]::CreateInstance([Type]::GetTypeFromProgID("Inventor.Application"))
try {
    $app.SilentOperation = $true
    $doc = $app.Documents.Open($asm, $false)
    try {
        $rows = foreach ($occ in $doc.ComponentDefinition.Occurrences) {
            $b = $occ.RangeBox
            [pscustomobject]@{
                occurrence = $occ.Name
                file       = Split-Path $occ.Definition.Document.FullFileName -Leaf
                suppressed = $occ.Suppressed
                visible    = $occ.Visible
                min_x = [math]::Round($b.MinPoint.X * 10, 1); max_x = [math]::Round($b.MaxPoint.X * 10, 1)
                min_y = [math]::Round($b.MinPoint.Y * 10, 1); max_y = [math]::Round($b.MaxPoint.Y * 10, 1)
                min_z = [math]::Round($b.MinPoint.Z * 10, 1); max_z = [math]::Round($b.MaxPoint.Z * 10, 1)
            }
        }
    }
    finally { $doc.Close($true) }
}
finally { $app.Quit() }

$rows | Export-Csv -NoTypeInformation -Encoding UTF8 $csvPath
$rows | Format-Table -AutoSize occurrence, suppressed, visible, min_x, max_x, min_y, max_y, min_z, max_z | Out-String -Width 250
$robot = $rows | Where-Object { $_.file -notlike "*Beacon*" -and -not $_.suppressed }
$env = [pscustomobject]@{
    x_mm = ($robot.max_x | Measure-Object -Maximum).Maximum - ($robot.min_x | Measure-Object -Minimum).Minimum
    y_mm = ($robot.max_y | Measure-Object -Maximum).Maximum - ($robot.min_y | Measure-Object -Minimum).Minimum
    z_mm = ($robot.max_z | Measure-Object -Maximum).Maximum - ($robot.min_z | Measure-Object -Minimum).Minimum
}
"Robot envelope excluding Beacon models (mm):"
$env | Format-List
