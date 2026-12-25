# Renders PNG frame sequences for the showcase clips (encoded to MP4 by encode_clips.py).
#
# Read-only with respect to the team's CAD: colours, positions, hidden parts and the added hook/cord
# exist only in memory, and every CAD document is closed WITHOUT saving. The only file this script
# saves is the new representative hook model in 05_test_data_and_analysis\representative_models\.
#
# Run with Inventor closed:
#   powershell -ExecutionPolicy Bypass -File 05_test_data_and_analysis\scripts\render_animation_frames.ps1 -FramesDir <dir> [-Scale 1.0]
# -Scale < 1 renders fewer frames (quick test).

param(
    [Parameter(Mandatory = $true)][string]$FramesDir,
    [double]$Scale = 1.0,
    [int]$Width = 1280,
    [int]$Height = 720,
    [string]$Only = ""      # optional comma-separated subset of clip names to render
)
$ErrorActionPreference = "Stop"
trap { Write-Output ("ERROR at line {0}: {1}" -f $_.InvocationInfo.ScriptLineNumber, $_.Exception.Message); Write-Output $_.InvocationInfo.Line; break }
$root = (Resolve-Path (Join-Path $PSScriptRoot "..\..")).Path
$cad = Join-Path $root "CAD files"
$modelDir = Join-Path $root "05_test_data_and_analysis\representative_models"
$hookPath = Join-Path $modelDir "generic_three_prong_hook.ipt"
New-Item -ItemType Directory -Force $FramesDir, $modelDir | Out-Null
if (@(Get-Process Inventor -ErrorAction SilentlyContinue).Count -gt 0) { throw "Close Inventor first so this script runs in its own instance." }
Add-Type -Path "C:\Program Files\Autodesk\Inventor 2027\Bin\Public Assemblies\Autodesk.Inventor.Interop.dll"

$app = [Activator]::CreateInstance([Type]::GetTypeFromProgID("Inventor.Application"))
$tg = $null
$OnlyList = @($Only -split "," | ForEach-Object { $_.Trim() } | Where-Object { $_ })
function Want($clip) { $OnlyList.Count -eq 0 -or $OnlyList -contains $clip }
function N([int]$n) { [math]::Max(2, [int][math]::Round($n * $Scale)) }
function P($x, $y, $z) { $tg.CreatePoint($x / 10, $y / 10, $z / 10) }        # mm -> cm (Inventor API units)
function V($x, $y, $z) { $tg.CreateVector($x, $y, $z) }

function New-Appearance($doc, $name, $r, $g, $b) {
    $a = $doc.Assets.Add([Inventor.AssetTypeEnum]::kAssetTypeAppearance, "Generic", "tx_$name", "TX $name")
    $a.Item("generic_diffuse").Value = $app.TransientObjects.CreateColor($r, $g, $b)
    return , $a   # an Asset is enumerable; the comma stops PowerShell unrolling it
}

function Hide-Aids($doc) {
    $vis = $doc.ObjectVisibility
    foreach ($prop in "AllWorkFeatures", "Sketches", "Sketches3D", "SketchDimensions", "ConstructionSurfaces",
                      "UserWorkPlanes", "UserWorkAxes", "UserWorkPoints", "OriginWorkPlanes", "OriginWorkAxes", "OriginWorkPoints") {
        try { $vis.$prop = $false } catch { }
    }
}

$opts = $null
function Save-Frame($clip, $i) {
    $dir = Join-Path $FramesDir $clip
    New-Item -ItemType Directory -Force $dir | Out-Null
    $out = Join-Path $dir ("f{0:D4}.png" -f $i)
    $view = $app.ActiveView
    try { $view.SaveAsBitmapWithOptions($out, $Width, $Height, $opts) } catch { $view.SaveAsBitmap($out, $Width, $Height) }
}

# Orbits the camera about the vertical (Y) axis through the current target.
function Render-Spin($clip, $frames, $tiltDeg, $extentMm = 0) {
    $cam = $app.ActiveView.Camera
    $cam.ViewOrientationType = [Inventor.ViewOrientationTypeEnum]::kIsoTopRightViewOrientation
    $cam.Fit()
    $cam.Apply()
    $t = $cam.Target
    $e = $cam.Eye
    $dx = $e.X - $t.X; $dz = $e.Z - $t.Z
    $rh = [math]::Sqrt($dx * $dx + $dz * $dz)
    $dist = [math]::Sqrt($rh * $rh + [math]::Pow($e.Y - $t.Y, 2))
    $rh = $dist * [math]::Cos($tiltDeg * [math]::PI / 180)
    $hy = $dist * [math]::Sin($tiltDeg * [math]::PI / 180)
    $a0 = [math]::Atan2($dz, $dx)
    for ($i = 0; $i -lt $frames; $i++) {
        $a = $a0 + 2 * [math]::PI * $i / $frames
        $cam = $app.ActiveView.Camera
        $cam.Target = $t
        $cam.Eye = $tg.CreatePoint($t.X + $rh * [math]::Cos($a), $t.Y + $hy, $t.Z + $rh * [math]::Sin($a))
        $cam.UpVector = $tg.CreateUnitVector(0, 1, 0)
        if ($extentMm -gt 0) { $cam.SetExtents($extentMm / 10, $extentMm * $Height / $Width / 10) }
        $cam.Apply()
        Save-Frame $clip $i
    }
}

function Set-View($targetMm, $eyeOffsetMm, $extentW, $extentH) {
    $cam = $app.ActiveView.Camera
    $cam.Target = P $targetMm[0] $targetMm[1] $targetMm[2]
    $cam.Eye = P ($targetMm[0] + $eyeOffsetMm[0]) ($targetMm[1] + $eyeOffsetMm[1]) ($targetMm[2] + $eyeOffsetMm[2])
    $cam.UpVector = $tg.CreateUnitVector(0, 1, 0)
    $cam.SetExtents($extentW / 10, $extentH / 10)
    $cam.Apply()
}

# Rotation (about an X-parallel axis through a centre, mm) then translation (mm), applied on top of the original placement.
function Move-Occ($occ, $orig, $angleRad, $centreMm, $dyMm) {
    $m = $orig.Copy()
    if ($angleRad -ne 0) {
        $r = $tg.CreateMatrix()
        $r.SetToRotation($angleRad, (V 1 0 0), (P $centreMm[0] $centreMm[1] $centreMm[2]))
        $m.TransformBy($r)
    }
    if ($dyMm -ne 0) {
        $t = $tg.CreateMatrix()
        $t.SetTranslation((V 0 ($dyMm / 10) 0))
        $m.TransformBy($t)
    }
    try { $occ.SetTransformWithoutConstraints($m) } catch { $occ.Transformation = $m }
}

function Ease([double]$u) { 0.5 - 0.5 * [math]::Cos([math]::PI * $u) }   # 0 -> 1 -> smooth

try {
    $app.SilentOperation = $true
    $app.Visible = $true
    $tg = $app.TransientGeometry
    $opts = $app.TransientObjects.CreateNameValueMap()
    $opts.Add("TransparentBackground", $true)

    # ------------------------------------------------------------ 1. representative 3-prong hook (new file)
    $tb = $app.TransientBRep
    $partTemplate = $app.FileManager.GetTemplateFile([Inventor.DocumentTypeEnum]::kPartDocumentObject)
    $hook = $app.Documents.Add([Inventor.DocumentTypeEnum]::kPartDocumentObject, $partTemplate, $true)
    # Hook axis along Y: eye at the top (Y = 0), overall length 70 mm, prongs at the bottom.
    $body = $tb.CreateSolidTorus((P 0 -6 0), 0.55, 0.15)                                  # eye ring in the XY plane, R 5.5 mm
    $parts = @(
        $tb.CreateSolidCylinderCone((P 0 -11 0), (P 0 -58 0), 0.22, 0.22, 0.22, [Type]::Missing)   # shank, D 4.4 mm
        $tb.CreateSolidSphere((P 0 -58 0), 0.3)
    )
    for ($k = 0; $k -lt 3; $k++) {
        $a = 2 * [math]::PI * $k / 3
        $c = [math]::Cos($a); $s = [math]::Sin($a)
        $parts += $tb.CreateSolidCylinderCone((P 0 -58 0), (P (14 * $c) -70 (14 * $s)), 0.2, 0.2, 0.2, [Type]::Missing)        # prong arm
        $parts += $tb.CreateSolidSphere((P (14 * $c) -70 (14 * $s)), 0.2)
        $parts += $tb.CreateSolidCylinderCone((P (14 * $c) -70 (14 * $s)), (P (19 * $c) -57 (19 * $s)), 0.2, 0.2, 0.04, [Type]::Missing)  # barb, tapering point
    }
    foreach ($p in $parts) { $tb.DoBoolean($body, $p, [Inventor.BooleanTypeEnum]::kBooleanTypeUnion) }
    $hdef = $hook.ComponentDefinition
    try {
        $bdef = $hdef.Features.NonParametricBaseFeatures.CreateDefinition()
        $col = $app.TransientObjects.CreateObjectCollection(); $col.Add($body) | Out-Null
        $bdef.BRepEntities = $col
        $bdef.OutputType = [Inventor.BaseFeatureOutputTypeEnum]::kSolidOutputType
        $hdef.Features.NonParametricBaseFeatures.AddByDefinition($bdef) | Out-Null
    } catch {
        $hdef.Features.NonParametricBaseFeatures.Add($body, [Type]::Missing) | Out-Null
    }
    $hook.PropertySets.Item("Summary Information").Item("Title").Value = "Generic three-prong hook (representation only, 70 mm)"
    $hook.SaveAs($hookPath, $false)
    $hook.Close($true)
    Write-Output "hook saved: $hookPath"

    # Close-up spin of the hook (reopened from disk; never re-saved)
    $hook = $app.Documents.Open($hookPath, $true)
    Hide-Aids $hook
    $hook.ActiveAppearance = New-Appearance $hook "Hook" 120 120 128
    if (Want "closeup_hook") { Render-Spin "closeup_hook" (N 120) 20 }
    $hook.Close($true)

    # ------------------------------------------------------------ 2. part close-ups (team CAD, unsaved)
    foreach ($spec in @(@("Spatula.ipt", "closeup_spatula", 192, 57, 43), @("CompleteHullV1.1.3.ipt", "closeup_floatie", 91, 141, 184))) {
        if (-not (Want $spec[1])) { continue }
        $d = $app.Documents.Open((Join-Path $cad $spec[0]), $true)
        try {
            Hide-Aids $d
            $ap = New-Appearance $d "p" $spec[2] $spec[3] $spec[4]
            $d.ActiveAppearance = $ap
            foreach ($sb in $d.ComponentDefinition.SurfaceBodies) {
                try { $sb.Appearance = $ap } catch { }
                foreach ($fc in $sb.Faces) { try { $fc.Appearance = $ap } catch { } }   # face-level colours override the body
            }
            Render-Spin $spec[1] (N 120) 22
        } finally { $d.Close($true) }
        Write-Output "rendered $($spec[1])"
    }

    # ------------------------------------------------------------ 3. assembly: colour-coded, one Beacon
    $asm = $app.Documents.Open((Join-Path $cad "FullBoatAssembly.iam"), $true)
    try {
        Hide-Aids $asm
        $groups = [ordered]@{
            "Hull" = @(@(91, 141, 184), @("CompleteHull*")); "Propulsion" = @(@(230, 126, 34), @("Turbine*"))
            "Electronics" = @(@(46, 139, 87), @("Robot-Brain*")); "Structure" = @(@(140, 140, 140), @("1x beam*", "2x beam*"))
            "Fishing" = @(@(142, 68, 173), @("Fishing Servo Mount*", "servo:*", "Spur Gear1:*", "Spur Gear2:1", "Spur Gear2:2", "Spool*"))
            "Net" = @(@(192, 57, 43), @("RACKOWNV1*", "BigGear*", "Spur Gear2:3", "Servo+Horn*", "Part5*", "Part6*", "Spatula*"))
            "Beacon" = @(@(241, 196, 15), @("MARLIN Beacon:2"))
        }
        $assets = @{}
        foreach ($g in $groups.Keys) { $c = $groups[$g][0]; $assets[$g] = New-Appearance $asm $g $c[0] $c[1] $c[2] }
        $occ = @{}
        foreach ($o in $asm.ComponentDefinition.Occurrences) {
            $occ[$o.Name] = $o
            if ($o.Name -eq "MARLIN Beacon:1") { $o.Visible = $false; continue }
            foreach ($g in $groups.Keys) { foreach ($pat in $groups[$g][1]) { if ($o.Name -like $pat) { $o.Appearance = $assets[$g] } } }
        }
        # Free the parts we animate (in memory only): suppress assembly constraints and unground.
        foreach ($cn in $asm.ComponentDefinition.Constraints) { try { $cn.Suppressed = $true } catch { } }
        foreach ($o in $asm.ComponentDefinition.Occurrences) { try { $o.Grounded = $false } catch { } }

        if (Want "spin_full_design") { Render-Spin "spin_full_design" (N 180) 18 950; Write-Output "rendered spin_full_design" }

        # ---- Net / gate: racks lift the fork (and carried Beacon) while the servo gears turn
        $lift = @("RACKOWNV1:1", "RACKOWNV1_MIR:1", "Spatula:1", "MARLIN Beacon:2")
        $gears = @{ "BigGear_Ver3_MIR:1" = @(47.5, 64.5, 59.5); "Spur Gear2:3" = @(179.5, 65.0, 59.5) }
        $orig = @{}
        foreach ($n in $lift + $gears.Keys) { $orig[$n] = $occ[$n].Transformation }
        $stroke = 120.0     # mm, illustrative
        $pitchR = 43.0      # mm, about BigGear_Ver3 OD / 2
        function Animate-Net($clip, $target, $eyeOff, $w, $h, $count, $hideNames = @()) {
            if (-not (Want $clip)) { return }
            foreach ($hn in $hideNames) { $occ[$hn].Visible = $false }
            Set-View $target $eyeOff $w $h
            $frames = N $count
            for ($i = 0; $i -lt $frames; $i++) {
                $u = $i / ($frames - 1)
                $dy = $stroke * (Ease ([math]::Min(1, 2 * $u)) - Ease ([math]::Max(0, 2 * $u - 1)))
                foreach ($n in $lift) { Move-Occ $occ[$n] $orig[$n] 0 $null $dy }
                foreach ($n in $gears.Keys) { Move-Occ $occ[$n] $orig[$n] ($dy / $pitchR) $gears[$n] 0 }
                $app.ActiveView.Update()
                Save-Frame $clip $i
            }
            foreach ($n in $orig.Keys) { $occ[$n].Transformation = $orig[$n] }
            foreach ($hn in $hideNames) { $occ[$hn].Visible = $true }
            Write-Output "rendered $clip"
        }
        Animate-Net "mechanism_net_gate" @(113, 110, 20) @(520, 260, 760) 980 551 120
        Animate-Net "closeup_mech_net_fork" @(113, 130, 90) @(420, 220, 760) 680 383 120
        Animate-Net "closeup_mech_net_gear_rack" @(47.5, 95, 40) @(-350, 300, 520) 330 186 120 @("MARLIN Beacon:2")   # Beacon hidden to show the gear-rack mesh

        # ---- Fishing: spools pay out cord, hooks descend below the hull, then wind back in
        $units = @(
            @{ spools = @("Spool Top V2.1:1", "Spool Middle V2.1:1", "Spool End V1.1:1", "Spur Gear2:1"); gear = "Spur Gear1:1"; x = 73.5 },
            @{ spools = @("Spool Top V2.1:2", "Spool Middle V2.1:2", "Spool End V1.1:2", "Spur Gear2:2"); gear = "Spur Gear1:2"; x = 155.5 }
        )
        $spoolC = @(0, 88.5, -67.5); $gearC = @(0, 132.5, -67.5)
        $orig = @{}
        foreach ($u_ in $units) { foreach ($n in $u_.spools + @($u_.gear)) { $orig[$n] = $occ[$n].Transformation } }
        $hooks = @()
        foreach ($u_ in $units) {
            $m = $tg.CreateMatrix(); $m.SetTranslation((V ($u_.x / 10) 2.0 (-4.5)))
            $hooks += $asm.ComponentDefinition.Occurrences.Add($hookPath, $m)
        }
        $hookApp = New-Appearance $asm "Hook" 110 110 118
        foreach ($h in $hooks) { $h.Appearance = $hookApp }
        # Cords are client graphics, rebuilt each frame (coordinate sets cannot be edited in place).
        $cordOk = $true
        function Draw-Cords($outMm) {
            $cd = $asm.ComponentDefinition
            try { $cd.ClientGraphicsCollection.Item("tx_cords").Delete() } catch { }
            try { $asm.GraphicsDataSetsCollection.Item("tx_cord_data").Delete() } catch { }
            $ds = $asm.GraphicsDataSetsCollection.Add("tx_cord_data")
            $cg = $cd.ClientGraphicsCollection.Add("tx_cords")
            $node = $cg.AddNode(1)
            for ($k = 0; $k -lt $units.Count; $k++) {
                $set = $ds.CreateCoordinateSet($k + 1)
                $set.Add(1, (P $units[$k].x 58 -45)) | Out-Null
                $set.Add(2, (P $units[$k].x (20 - $outMm) -45)) | Out-Null
                $lg = $node.AddLineGraphics()
                $lg.CoordinateSet = $set
                $lg.LineWeight = 3
            }
        }
        try { Draw-Cords 0 } catch { $cordOk = $false; Write-Output "cord graphics unavailable: $($_.Exception.Message)" }

        $drop = 300.0       # mm, illustrative: hook lowered well below the hull (the real reach is about 500 mm)
        $drumR = 30.0       # mm, assumed drum radius (unmeasured)
        function Animate-Spool($clip, $target, $eyeOff, $w, $h, $count) {
            if (-not (Want $clip)) { return }
            Set-View $target $eyeOff $w $h
            $frames = N $count
            for ($i = 0; $i -lt $frames; $i++) {
                $u = $i / ($frames - 1)
                $out = $drop * (Ease ([math]::Min(1, 2 * $u)) - Ease ([math]::Max(0, 2 * $u - 1)))
                $theta = $out / $drumR
                foreach ($u_ in $units) {
                    foreach ($n in $u_.spools) { Move-Occ $occ[$n] $orig[$n] (-$theta) @($u_.x, $spoolC[1], $spoolC[2]) 0 }
                    Move-Occ $occ[$u_.gear] $orig[$u_.gear] ($theta / 2.8) @($u_.x, $gearC[1], $gearC[2]) 0
                }
                for ($k = 0; $k -lt $hooks.Count; $k++) {
                    $m = $tg.CreateMatrix(); $m.SetTranslation((V ($units[$k].x / 10) ((20 - $out) / 10) (-4.5)))
                    $hooks[$k].Transformation = $m
                }
                if ($cordOk) { Draw-Cords $out }
                $app.ActiveView.Update()
                Save-Frame $clip $i
            }
            Write-Output "rendered $clip (cord graphics: $cordOk)"
        }
        Animate-Spool "mechanism_spool" @(113, -70, -60) @(560, 200, -860) 1180 664 150   # from the stern, so the spools face the camera
        Animate-Spool "closeup_mech_spool" @(113, 90, -70) @(-250, 650, -380) 420 236 120
    }
    finally { $asm.Close($true) }   # SkipSave: nothing is written to the team's CAD
}
finally { $app.Quit() }
