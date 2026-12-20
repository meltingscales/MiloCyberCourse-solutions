# F1: make a project folder with a script.
#
# Creates, inside the CURRENT folder:
#   <ProjectName>\docs   <ProjectName>\images   <ProjectName>\notes
#   <ProjectName>\notes\todo.txt   containing one line:  TODO for <ProjectName>
# Then prints exactly one line:
#   Created <ProjectName> with 3 folders
# Use $ProjectName everywhere: the grader also runs it with a different name.

$ProjectName = "lighthouse"

New-Item -ItemType Directory -Force -Path "$ProjectName\docs" | Out-Null
New-Item -ItemType Directory -Force -Path "$ProjectName\images" | Out-Null
New-Item -ItemType Directory -Force -Path "$ProjectName\notes" | Out-Null
Set-Content -Path "$ProjectName\notes\todo.txt" -Value "TODO for $ProjectName"

Write-Output "Created $ProjectName with 3 folders"
