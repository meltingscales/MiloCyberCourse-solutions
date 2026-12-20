# F7: turn letter.docx (in the current folder) into plain text.
#
# Prints every paragraph of the document that isn't empty, one per line, in order,
# and saves the same lines in letter.txt.

# A .docx file is a zip file. Open it (.NET needs the full path), and read the part with the text: word/document.xml
Add-Type -AssemblyName System.IO.Compression.FileSystem
$path = (Resolve-Path -Path letter.docx).Path
$zip = [System.IO.Compression.ZipFile]::OpenRead($path)
$reader = New-Object System.IO.StreamReader($zip.GetEntry("word/document.xml").Open())
[xml]$document = $reader.ReadToEnd()
$reader.Close()
$zip.Dispose()

# Every paragraph is a <w:p> element. Its .InnerText is all of its text joined together.
$lines = foreach ($paragraph in $document.GetElementsByTagName("w:p")) {
    if ($paragraph.InnerText -ne "") {
        $paragraph.InnerText
    }
}

$lines | Set-Content -Path letter.txt
$lines
