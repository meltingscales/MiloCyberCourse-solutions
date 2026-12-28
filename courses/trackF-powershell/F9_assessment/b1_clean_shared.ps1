# F9, version B, script 1: clean up the shared folder.
#
# The folder "shared" (inside the current folder) is a mess.
# 1. Make the folders shared\Trash and shared\Archive (always both).
# 2. Go through the files in shared, sorted by name:
#      .log .tmp   -> Trash
#      .zip        -> Archive
#    Print one line for each file that you move:   <name> -> <folder>
#    Any other file stays where it is (print nothing for it).
# 3. Print:   Moved <number of moved files> files (<their size added up> bytes), left <number of files that stayed>

New-Item -ItemType Directory -Force -Path shared\Trash, shared\Archive | Out-Null

$moved = 0
$bytes = 0
$left = 0
foreach ($file in Get-ChildItem -Path shared -File | Sort-Object Name) {
    if ($file.Extension -in ".log", ".tmp") {
        $folder = "Trash"
    } elseif ($file.Extension -eq ".zip") {
        $folder = "Archive"
    } else {
        $folder = ""
    }

    if ($folder -ne "") {
        $moved = $moved + 1
        $bytes = $bytes + $file.Length
        Move-Item -Path $file.FullName -Destination "shared\$folder"
        Write-Output "$($file.Name) -> $folder"
    } else {
        $left = $left + 1
    }
}
Write-Output "Moved $moved files ($bytes bytes), left $left"
