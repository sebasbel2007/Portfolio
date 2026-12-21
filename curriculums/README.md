# Curriculums — respaldos

Fuente de verdad: esta carpeta (`Portfolio/curriculums/`).

Los CVs se generan acá y se replican en tres lugares:

| Ubicación | Ruta |
| --- | --- |
| Repo (GitHub) | `Portfolio/curriculums/` |
| Escritorio | `C:\Users\sebas\Desktop\curriculums` |
| Google Drive | `Mi unidad / curriculums` (cuenta `sebastianbeltranbedoya@gmail.com`) |

## Sincronizar

Desde cualquier terminal de PowerShell:

```powershell
& 'C:\Users\sebas\Documents\GitHub\Portfolio\sincronizar-curriculums.ps1'
```

El script copia el contenido del repo al escritorio y a Drive. Usa `rclone copy`
(no `sync`), así que nunca borra archivos que hayas agregado manualmente en Drive.

## Detalle técnico

- rclone: `C:\Users\sebas\AppData\Local\Programs\rclone\rclone.exe`
- Config: `%APPDATA%\rclone\rclone.conf`
- Remote: `gdrive-second` (Drive completo, con client OAuth propio para evitar el
  límite de frecuencia del client compartido de rclone).
- Para descargar desde el celular: Drive → carpeta `curriculums`.
