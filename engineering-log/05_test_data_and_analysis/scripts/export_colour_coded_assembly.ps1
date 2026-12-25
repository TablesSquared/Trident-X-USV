# Renders FullBoatAssembly.iam colour-coded by subsystem, with only the carried Beacon shown.
# Read-only: appearance overrides and visibility changes are made in memory and the document is
# closed WITHOUT saving. Run with Inventor closed:
#   powershell -ExecutionPolicy Bypass -File 05_test_data_and_analysis\scripts\export_colour_coded_assembly.ps1
# Output: 07_figures_and_diagrams\cad_renders\full_boat_assembly_colour_coded_{iso,front,right,top}.png

$ErrorActionPreference = "Stop"
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..")).Path
$asm = Join-Path $root "CAD files\FullBoatAssembly.iam"
$outDir = Join-Path $root "07_figures_and_diagrams\cad_renders"
if (@(Get-Process Inventor -ErrorAction SilentlyContinue).Count -gt 0) { throw "Close Inventor first so this script runs in its own instance." }
Add-Type -Path "C:\Program Files\Autodesk\Inventor 2027\Bin\Public Assemblies\Autodesk.Inventor.Interop.dll"

# Subsystem -> colour (R, G, B) and the occurrence-name patterns that belong to it.
$groups = [ordered]@{
    "Hull"        = @(@(91, 141, 184),  @("CompleteHull*"))
    "Propulsion"  = @(@(230, 126, 34),  @("Turbine*"))
    "Electronics" = @(@(46, 139, 87),   @("Robot-Brain*"))
    "Structure"   = @(@(140, 140, 140), @("1x beam*", "2x beam*"))
    "Fishing"     = @(@(142, 68, 173),  @("Fishing Servo Mount*", "servo:*", "Spur Gear1:*", "Spur Gear2:1", "Spur Gear2:2", "Spool*"))
    "Net"         = @(@(192, 57, 43),   @("RACKOWNV1*", "BigGear*", "Spur Gear2:3", "Servo+Horn*", "Part5*", "Part6*", "Spatula*"))
    "Beacon"      = @(@(241, 196, 15),  @("MARLIN Beacon:2"))
}
$hide = @("MARLIN Beacon:1")   # the floating Beacon ahead of the bow

$app = [Activator]::CreateInstance([Type]::GetTypeFromProgID("Inventor.Application"))
try {
    $app.SilentOperation = $true
    $app.Visible = $true
    $doc = $app.Documents.Open($asm, $true)
    try {
        $assets = @{}
        foreach ($g in $groups.Keys) {
            $rgb = $groups[$g][0]
            $a = $doc.Assets.Add([Inventor.AssetTypeEnum]::kAssetTypeAppearance, "Generic", "tx_$g", "TX $g")
            $a.Item("generic_diffuse").Value = $app.TransientObjects.CreateColor($rgb[0], $rgb[1], $rgb[2])
            $assets[$g] = $a
        }
        $unmatched = @()
        foreach ($occ in $doc.ComponentDefinition.Occurrences) {
            if ($hide -contains $occ.Name) { $occ.Visible = $false; continue }
            $hit = $null
            foreach ($g in $groups.Keys) { foreach ($pat in $groups[$g][1]) { if (-not $hit -and $occ.Name -like $pat) { $hit = $g } } }
            if ($hit) { $occ.Appearance = $assets[$hit] } else { $unmatched += $occ.Name }
        }
        "Unmatched occurrences (left as-is): " + ($unmatched -join ", ")

        # Hide modelling aids (sketches, their dimensions, work planes/axes/points, surfaces).
        $vis = $doc.ObjectVisibility
        foreach ($prop in "AllWorkFeatures", "Sketches", "Sketches3D", "SketchDimensions", "ConstructionSurfaces",
                          "UserWorkPlanes", "UserWorkAxes", "UserWorkPoints", "OriginWorkPlanes", "OriginWorkAxes", "OriginWorkPoints") {
            try { $vis.$prop = $false } catch { }
        }
        $app.ActiveView.Update()

        $view = $app.ActiveView
        $opts = $app.TransientObjects.CreateNameValueMap()
        $opts.Add("TransparentBackground", $true)
        $views = @{
            "iso"   = [Inventor.ViewOrientationTypeEnum]::kIsoTopRightViewOrientation
            "front" = [Inventor.ViewOrientationTypeEnum]::kFrontViewOrientation
            "right" = [Inventor.ViewOrientationTypeEnum]::kRightViewOrientation
            "top"   = [Inventor.ViewOrientationTypeEnum]::kTopViewOrientation
        }
        foreach ($k in $views.Keys) {
            $cam = $view.Camera
            $cam.ViewOrientationType = $views[$k]
            $cam.Fit()
            $cam.Apply()
            $out = Join-Path $outDir "full_boat_assembly_colour_coded_$k.png"
            try { $view.SaveAsBitmapWithOptions($out, 2000, 1400, $opts) } catch { $view.SaveAsBitmap($out, 2000, 1400) }
            "saved $out"
        }
    }
    finally { $doc.Close($true) }   # SkipSave: overrides are never written to the CAD
}
finally { $app.Quit() }
