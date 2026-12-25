# [cheesecake] Colours the assembly, then exports renders, raw meshes (for build_glb.py) and STEP
# [cheesecake] Read-only: colours live in memory, the document closes WITHOUT saving
# usage: pwsh -File cad/tools/export_coloured_model.ps1 -MeshDir <empty temp folder>
param([Parameter(Mandatory)][string]$MeshDir, [double]$ToleranceMm = 0.15, [switch]$MeshOnly)
$ErrorActionPreference = "Stop"
if (@(Get-Process Inventor -ErrorAction SilentlyContinue).Count -gt 0) { throw "Close Inventor first." }
$cad = (Resolve-Path (Join-Path $PSScriptRoot "..")).Path
$asm = Join-Path $cad "inventor\FullBoatAssembly.iam"
$interop = Get-ChildItem "C:\Program Files\Autodesk\Inventor *\Bin\Public Assemblies\Autodesk.Inventor.Interop.dll" | Select-Object -Last 1
Add-Type -Path $interop.FullName
New-Item -ItemType Directory -Force $MeshDir, "$cad\export", "$cad\renders" | Out-Null

# [cheesecake] first matching rule wins; unmatched parts (Brain, servos) keep their CAD colours
$palette = Get-Content (Join-Path $PSScriptRoot "palette.json") -Raw | ConvertFrom-Json

# [cheesecake] imported kit parts name their face colours "R,G,B"
function Get-FaceColour($face) {
    try { $name = $face.Appearance.DisplayName } catch { return "" }
    if ($name -match '^\d+,\d+,\d+$') { return $name }
    return ""
}

# [cheesecake] $shape is a SurfaceBody or a Face
function Export-Mesh($shape, [string]$file) {
    [int]$vc = 0; [int]$fc = 0
    [double[]]$xyz = @(); [double[]]$nrm = @(); [int[]]$tri = @()
    $shape.CalculateFacets($ToleranceMm / 10, [ref]$vc, [ref]$fc, [ref]$xyz, [ref]$nrm, [ref]$tri)
    $f = [single[]]::new($xyz.Length)
    for ($i = 0; $i -lt $xyz.Length; $i++) { $f[$i] = $xyz[$i] * 10 }
    $bytes = [byte[]]::new(4 * ($f.Length + $tri.Length))
    [Buffer]::BlockCopy($f, 0, $bytes, 0, 4 * $f.Length)
    [Buffer]::BlockCopy($tri, 0, $bytes, 4 * $f.Length, 4 * $tri.Length)
    [IO.File]::WriteAllBytes((Join-Path $MeshDir $file), $bytes)
    return $vc, $fc
}

$app = [Activator]::CreateInstance([Type]::GetTypeFromProgID("Inventor.Application"))
try {
    "Inventor started"
    $app.SilentOperation = $true
    $app.Visible = $true
    "opening assembly"
    $doc = $app.Documents.Open($asm, $true)
    try {
        $outside = @($doc.AllReferencedDocuments | Where-Object { -not $_.FullFileName.StartsWith($cad) } | ForEach-Object FullFileName)
        "references: $($doc.AllReferencedDocuments.Count), outside this repo: $($outside.Count)"
        $outside | Select-Object -First 5

        $assets = @{}
        foreach ($rule in $palette.rules) {
            $a = $doc.Assets.Add([Inventor.AssetTypeEnum]::kAssetTypeAppearance, "Generic", "tx_$($rule.id)", "TX $($rule.id)")
            $a.Item("generic_diffuse").Value = $app.TransientObjects.CreateColor($rule.rgb[0], $rule.rgb[1], $rule.rgb[2])
            $assets[$rule.id] = $a
        }
        foreach ($occ in $doc.ComponentDefinition.Occurrences) {
            if (@($palette.hide | Where-Object { $occ.Name -like $_ }).Count) { $occ.Visible = $false; continue }
            foreach ($rule in $palette.rules) {
                if (@($rule.match | Where-Object { $occ.Name -like $_ }).Count) { $occ.Appearance = $assets[$rule.id]; break }
            }
        }
        foreach ($p in "AllWorkFeatures", "Sketches", "Sketches3D", "SketchDimensions", "ConstructionSurfaces") {
            try { $doc.ObjectVisibility.$p = $false } catch { }
        }

        "colours applied"

        if (-not $MeshOnly) {
            # [cheesecake] renders
            $view = $app.ActiveView
            $opts = $app.TransientObjects.CreateNameValueMap()
            $opts.Add("TransparentBackground", $true)
            $views = [ordered]@{ iso = "kIsoTopRightViewOrientation"; front = "kFrontViewOrientation"; right = "kRightViewOrientation"; top = "kTopViewOrientation" }
            foreach ($k in $views.Keys) {
                $cam = $view.Camera
                $cam.ViewOrientationType = [Inventor.ViewOrientationTypeEnum]::($views[$k])
                $cam.Fit(); $cam.Apply(); $view.Update()
                $view.SaveAsBitmapWithOptions("$cad\renders\trident-x_$k.png", 2000, 1400, $opts)
            }
            "renders saved"
        }

        # [cheesecake] meshes: one .bin (float32 xyz in mm, then int32 triangles) per body or face
        $index = @()
        $n = 0; $nb = 0
        foreach ($leaf in $doc.ComponentDefinition.Occurrences.AllLeafOccurrences()) {
            if (-not $leaf.Visible) { continue }
            $path = @($leaf.OccurrencePath | ForEach-Object Name)
            $inPalette = @($palette.rules.match | Where-Object { $path[0] -like $_ }).Count -gt 0
            foreach ($body in $leaf.SurfaceBodies) {
                if (-not $body.Visible) { continue }
                # [cheesecake] palette parts are one colour; other parts are split when their faces differ
                $shapes = @(, @($body, ""))
                if (-not $inPalette) {
                    $faces = @(foreach ($face in $body.Faces) { , @($face, (Get-FaceColour $face)) })
                    $names = @($faces | ForEach-Object { $_[1] } | Select-Object -Unique)
                    if ($names.Count -eq 1) { $shapes = @(, @($body, $names[0])) } else { $shapes = $faces }
                }
                foreach ($s in $shapes) {
                    $file = "{0:d4}.bin" -f $n; $n++
                    $size = Export-Mesh $s[0] $file
                    $rgb = if ($s[1]) { @($s[1] -split "," | ForEach-Object { [int]$_ }) } else { $null }
                    $index += [pscustomobject]@{ file = $file; path = $path; body = $nb; verts = $size[0]; tris = $size[1]; rgb = $rgb }
                }
                $nb++
            }
        }
        [IO.File]::WriteAllText((Join-Path $MeshDir "index.json"), (ConvertTo-Json $index -Depth 4))
        if ($n -eq 0) { throw "No bodies meshed." }
        "meshes: $nb bodies in $n pieces, $(($index | Measure-Object tris -Sum).Sum) triangles"

        if (-not $MeshOnly) {
            $step = "$cad\export\Trident-X_coloured.stp"
            $doc.SaveAs($step, $true)
            # [cheesecake] drop the Windows user name from the STEP header
            $txt = [IO.File]::ReadAllText($step, [Text.Encoding]::Latin1)
            $txt = ([regex]"/\* author \*/ \('[^']*'\)").Replace($txt, "/* author */ ('')", 1)
            [IO.File]::WriteAllText($step, $txt, [Text.Encoding]::Latin1)
            "STEP: {0:n1} MB" -f ((Get-Item $step).Length / 1MB)
        }
    } finally { $doc.Close($true) }
} finally { $app.Quit() }
