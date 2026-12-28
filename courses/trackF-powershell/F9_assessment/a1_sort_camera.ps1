# F9, version A, script 1: sort the photos by size.
#
# The folder "camera" (inside the current folder) is full of photos.
# 1. Make the folders camera\Big and camera\Small (always both).
# 2. Go through the files in camera, sorted by name. Move a file of more than 20000 bytes to Big, and every other file to Small.
#    Print one line for each file:   <name> -> Big    or    <name> -> Small
# 3. Print:   <number of big files> big, <number of small files> small, <size of all files added up> bytes

New-Item -ItemType Directory -Force -Path camera\Big, camera\Small | Out-Null

$big = 0
$small = 0
$bytes = 0
foreach ($file in Get-ChildItem -Path camera -File | Sort-Object Name) {
    $bytes = $bytes + $file.Length
    if ($file.Length -gt 20000) {
        $folder = "Big"
        $big = $big + 1
    } else {
        $folder = "Small"
        $small = $small + 1
    }
    Move-Item -Path $file.FullName -Destination "camera\$folder"
    Write-Output "$($file.Name) -> $folder"
}
Write-Output "$big big, $small small, $bytes bytes"
