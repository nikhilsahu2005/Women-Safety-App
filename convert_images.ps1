Add-Type -AssemblyName System.Drawing
$jpgs = Get-ChildItem report_assets\*.jpg
foreach ($img in $jpgs) {
    $bmp = [System.Drawing.Bitmap]::FromFile($img.FullName)
    $pngPath = $img.FullName.Replace('.jpg', '.png')
    $bmp.Save($pngPath, [System.Drawing.Imaging.ImageFormat]::Png)
    $bmp.Dispose()
    Write-Host "Converted $($img.Name) to PNG"
}
