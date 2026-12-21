# Curriculums — respaldos

Fuente de verdad: esta carpeta (`Portfolio/curriculums/`).

Los CVs se generan acá y se replican en tres lugares. Archivos actuales:

| Archivo | Qué es |
| --- | --- |
| `00_PANORAMA_TECNICO.txt` |Inventario de competencias (fuente de verdad para todos los CVs) |
| `Sebastian_Beltran_CV_Sanatorio_Modelo.txt` | CV ATS en texto plano para Sanatorio Modelo |
| `Sebastian_Beltran_CV_Sanatorio_Modelo.docx` | CV ATS en Word (una columna, sin tablas, con foto) |
| `generar_cv.py` | Generador reproducible de los archivos anteriores |
| `foto cv.jpeg`, `diploma.jpeg`, `certificado.jpeg` | Foto y documentos fuente |

Todos los CVs incluyen el título de Técnico en Programación, las 200 horas de
prácticas profesionalizantes y el hecho de ser egresado abanderado con el mejor
promedio (9.17), además del link al portfolio web.

Para regenerar los archivos:

```powershell
python '.\curriculums\generar_cv.py'
```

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
