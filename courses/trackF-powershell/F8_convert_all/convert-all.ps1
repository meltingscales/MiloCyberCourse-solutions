# F8: convert every Word document in the folder "inbox" to Markdown.
#
# For each .docx file in inbox (sorted by name):
#   * write converted\<name without .docx>.md: each paragraph that isn't empty, with an empty line between paragraphs.
#     A paragraph with the style Heading1 starts with "# ", one with Heading2 starts with "## ".
#   * print:   <file name>: <headings> headings, <paragraphs> paragraphs, <words> words
#     headings   = how many Heading1 or Heading2 paragraphs
#     paragraphs = how many other paragraphs that aren't empty
#     words      = how many words in all of them together (headings too), counting words separated by spaces
# Also write converted\index.csv with the columns file, headings, paragraphs, words (one row per document),
# and finally print:   Converted <number of documents> documents

Add-Type -AssemblyName System.IO.Compression.FileSystem

# Returns one object per paragraph that isn't empty, with .Style ("" if it has none) and .Text
function Get-DocxParagraphs($Path) {
    $zip = [System.IO.Compression.ZipFile]::OpenRead((Resolve-Path -Path $Path).Path)
    $reader = New-Object System.IO.StreamReader($zip.GetEntry("word/document.xml").Open())
    [xml]$document = $reader.ReadToEnd()
    $reader.Close()
    $zip.Dispose()

    foreach ($paragraph in $document.GetElementsByTagName("w:p")) {
        if ($paragraph.InnerText -ne "") {
            $style = ""
            $styleElement = $paragraph.GetElementsByTagName("w:pStyle") | Select-Object -First 1
            if ($styleElement) {
                $style = $styleElement.GetAttribute("w:val")
            }
            [pscustomobject]@{ Style = $style; Text = $paragraph.InnerText }
        }
    }
}

New-Item -ItemType Directory -Force -Path converted | Out-Null

$index = @()
foreach ($file in Get-ChildItem -Path inbox -Filter *.docx | Sort-Object Name) {
    $markdown = @()
    $headings = 0
    $paragraphs = 0
    $words = 0
    foreach ($p in Get-DocxParagraphs $file.FullName) {
        if ($p.Style -eq "Heading1") {
            $markdown += "# " + $p.Text
            $headings = $headings + 1
        } elseif ($p.Style -eq "Heading2") {
            $markdown += "## " + $p.Text
            $headings = $headings + 1
        } else {
            $markdown += $p.Text
            $paragraphs = $paragraphs + 1
        }
        $words = $words + @($p.Text -split " " | Where-Object { $_ -ne "" }).Count
    }

    $markdown -join "`n`n" | Set-Content -Path "converted\$($file.BaseName).md"
    Write-Output "$($file.Name): $headings headings, $paragraphs paragraphs, $words words"
    $index += [pscustomobject]@{ file = $file.Name; headings = $headings; paragraphs = $paragraphs; words = $words }
}

$index | Export-Csv -Path converted\index.csv -NoTypeInformation
Write-Output "Converted $($index.Count) documents"
