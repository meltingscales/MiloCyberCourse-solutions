# F3: tidy the folder "downloads" (inside the current folder).
#
# 1. Make the folders downloads\Images, downloads\Documents and downloads\Programs (always all three).
# 2. Go through the files in downloads, sorted by name, and move each one by its extension:
#      .jpg .jpeg .png .gif         -> Images
#      .pdf .docx .txt .csv .xlsx   -> Documents
#      .exe .msi                    -> Programs
#    and print one line per moved file:   <name> -> <folder>
#    Any other file stays where it is (print nothing for it).
# 3. Print:   Moved <number moved> files, left <number left>

New-Item -ItemType Directory -Force -Path downloads\Images, downloads\Documents, downloads\Programs | Out-Null

$moved = 0
$left = 0
foreach ($file in Get-ChildItem -Path downloads -File | Sort-Object Name) {
    if ($file.Extension -in ".jpg", ".jpeg", ".png", ".gif") {
        $folder = "Images"
    } elseif ($file.Extension -in ".pdf", ".docx", ".txt", ".csv", ".xlsx") {
        $folder = "Documents"
    } elseif ($file.Extension -in ".exe", ".msi") {
        $folder = "Programs"
    } else {
        $folder = ""
    }

    if ($folder -ne "") {
        Move-Item -Path $file.FullName -Destination "downloads\$folder"
        Write-Output "$($file.Name) -> $folder"
        $moved = $moved + 1
    } else {
        $left = $left + 1
    }
}
Write-Output "Moved $moved files, left $left"
