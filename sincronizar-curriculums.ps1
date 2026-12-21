# Sincroniza la carpeta curriculums del repo al escritorio y a Google Drive.
# Fuente de verdad: Portfolio/curriculums/
$ErrorActionPreference = 'Stop'

$repo = 'C:\Users\sebas\Documents\GitHub\Portfolio\curriculums'
$desk = 'C:\Users\sebas\Desktop\curriculums'
$rc   = "$env:LOCALAPPDATA\Programs\rclone\rclone.exe"
$cfg  = "$env:APPDATA\rclone\rclone.conf"

New-Item -ItemType Directory -Force -Path $desk | Out-Null

$items = Get-ChildItem -Path $repo -Force | Where-Object { $_.Name -notlike '~$*' }
foreach ($item in $items) {
    Copy-Item -Path $item.FullName -Destination $desk -Recurse -Force
}

# copy (no sync) para no borrar archivos que agregues a mano en Drive
& $rc copy $repo 'gdrive-second:curriculums' --config $cfg --exclude '~$*'

Write-Output 'OK: repo -> escritorio -> Google Drive'
