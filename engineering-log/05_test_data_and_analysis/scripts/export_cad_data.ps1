# Exports renders and mass/size properties from the pack-and-go CAD in "CAD files/".
#
# Read-only: every document is opened, measured, rendered and closed WITHOUT saving.
# Runs in its own new Inventor instance so an already-open Inventor session is untouched.
#
# Run from the repository root:
#   powershell -ExecutionPolicy Bypass -File 05_test_data_and_analysis\scripts\export_cad_data.ps1
#
# Outputs:
#   07_figures_and_diagrams\cad_renders\*.png
#   05_test_data_and_analysis\derived\cad_mass_and_size_properties.csv

$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..")).Path
$cad = Join-Path $root "CAD files"
$renderDir = Join-Path $root "07_figures_and_diagrams\cad_renders"
$csvPath = Join-Path $root "05_test_data_and_analysis\derived\cad_mass_and_size_properties.csv"
New-Item -ItemType Directory -Force $renderDir | Out-Null

Add-Type -Path "C:\Program Files\Autodesk\Inventor 2027\Bin\Public Assemblies\Autodesk.Inventor.Interop.dll"
$iso = [Inventor.ViewOrientationTypeEnum]::kIsoTopRightViewOrientation
$top = [Inventor.ViewOrientationTypeEnum]::kTopViewOrientation
$front = [Inventor.ViewOrientationTypeEnum]::kFrontViewOrientation
$right = [Inventor.ViewOrientationTypeEnum]::kRightViewOrientation

# file -> (output base name, views to render)
$targets = [ordered]@{
    "FullBoatAssembly.iam"        = @("full_boat_assembly", @($iso, $top, $front, $right))
    "CompleteHullV1.1.3.ipt"      = @("hull_v1_1_3", @($iso, $top, $front, $right))
    "Turbine V5.3.2.ipt"          = @("turbine_v5_3_2", @($iso))
    "Spool Top V2.1.ipt"          = @("fishing_spool_top_v2_1", @($iso))
    "Spool Middle V2.1.ipt"       = @("fishing_spool_middle_v2_1", @($iso))
    "Spool End V1.1.ipt"          = @("fishing_spool_end_v1_1", @($iso))
    "Spur Gear1 V2.1.ipt"         = @("fishing_spur_gear1_v2_1", @($iso, $front))
    "Spur Gear2 V2.1.ipt"         = @("fishing_spur_gear2_v2_1", @($iso, $front))
    "Fishing Servo Mount V1.3.1.ipt" = @("fishing_servo_mount_v1_3_1", @($iso))
    "RACKOWNV1.ipt"               = @("net_rack_v1", @($iso))
    "BigGear_Ver3.ipt"            = @("net_big_gear_v3", @($iso, $front))
    "Spatula.ipt"                 = @("net_spatula", @($iso))
    "Part5.ipt"                   = @("net_part5", @($iso))
    "Part6.ipt"                   = @("net_part6", @($iso))
    "MARLIN Beacon.ipt"           = @("marlin_beacon", @($iso))
}
$viewNames = @{ $iso = "iso"; $top = "top"; $front = "front"; $right = "right" }

$before = @(Get-Process Inventor -ErrorAction SilentlyContinue | ForEach-Object Id)
$app = [Activator]::CreateInstance([Type]::GetTypeFromProgID("Inventor.Application"))
$after = @(Get-Process Inventor | ForEach-Object Id)
$ownPid = @($after | Where-Object { $before -notcontains $_ })
if ($ownPid.Count -ne 1) { throw "Did not get a separate Inventor instance; aborting so the open session is not touched." }
Write-Output "Started separate Inventor instance PID $($ownPid[0])"

$rows = @()
try {
    $app.SilentOperation = $true
    $app.Visible = $true
    foreach ($file in $targets.Keys) {
        $path = Join-Path $cad $file
        $base, $views = $targets[$file]
        Write-Output "Opening $file"
        $doc = $app.Documents.Open($path, $true)
        try {
            if ($file -like "*.iam") {
                $outside = @($doc.AllReferencedDocuments | Where-Object { -not $_.FullFileName.StartsWith($cad) } | ForEach-Object FullFileName)
                Write-Output ("  {0} referenced documents, {1} resolved outside 'CAD files'" -f $doc.AllReferencedDocuments.Count, $outside.Count)
                $outside | Select-Object -First 5 | ForEach-Object { Write-Output "    $_" }
            }
            $def = $doc.ComponentDefinition
            $mp = $def.MassProperties
            $com = $mp.CenterOfMass
            $box = $def.RangeBox
            $material = ""
            try { $material = $doc.ActiveMaterial.DisplayName } catch { }
            # Inventor API units: cm, kg. Convert lengths to mm.
            $rows += [pscustomobject]@{
                file             = $file
                material         = $material
                mass_kg          = [math]::Round($mp.Mass, 4)
                volume_cm3       = [math]::Round($mp.Volume, 2)
                size_x_mm        = [math]::Round(($box.MaxPoint.X - $box.MinPoint.X) * 10, 1)
                size_y_mm        = [math]::Round(($box.MaxPoint.Y - $box.MinPoint.Y) * 10, 1)
                size_z_mm        = [math]::Round(($box.MaxPoint.Z - $box.MinPoint.Z) * 10, 1)
                min_x_mm         = [math]::Round($box.MinPoint.X * 10, 1)
                min_y_mm         = [math]::Round($box.MinPoint.Y * 10, 1)
                min_z_mm         = [math]::Round($box.MinPoint.Z * 10, 1)
                com_x_mm         = [math]::Round($com.X * 10, 1)
                com_y_mm         = [math]::Round($com.Y * 10, 1)
                com_z_mm         = [math]::Round($com.Z * 10, 1)
            }
            $view = $app.ActiveView
            foreach ($v in $views) {
                $cam = $view.Camera
                $cam.ViewOrientationType = $v
                $cam.Fit()
                $cam.Apply()
                $out = Join-Path $renderDir ("{0}_{1}.png" -f $base, $viewNames[$v])
                $view.SaveAsBitmap($out, 1600, 1000)
            }
        }
        finally {
            $doc.Close($true)   # SkipSave = true: never write to the CAD files
        }
    }
}
finally {
    $app.Quit()
}
$rows | Export-Csv -NoTypeInformation -Encoding UTF8 $csvPath
$rows | Format-Table file, material, mass_kg, size_x_mm, size_y_mm, size_z_mm, com_x_mm, com_y_mm, com_z_mm -AutoSize
