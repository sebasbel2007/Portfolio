# Curriculums — estructura

```
curriculums/
├── Sebastian_Beltran_CV_Sanatorio_Modelo.pdf   <- entregable (enviar este)
├── estructura/                                  <- fuentes, no enviar
│   ├── generar_cv.py            <- genera .txt, .docx y el PDF final
│   ├── Sebastian_Beltran_CV_Sanatorio_Modelo.txt
│   ├── Sebastian_Beltran_CV_Sanatorio_Modelo.docx
│   ├── 00_PANORAMA_TECNICO.txt
│   └── README.md
└── img/                                         <- foto y documentos fuente
    ├── foto cv.jpeg
    ├── diploma.jpeg
    └── certificado.jpeg
```

El CV entregable es el **PDF** de una sola página. El `.docx` existe solo como
paso intermedio para generar el PDF, y el `.txt` es la fuente editable.

## Regenerar el CV

```powershell
python '.\curriculums\estructura\generar_cv.py'
```

Un solo comando genera el PDF en la raíz de `curriculums/`, usando reportlab
(sin Word, sin diálogos). El PDF queda en una sola página A4 y con texto
seleccionable para los filtros ATS.

Luego sincronizar:

```powershell
& '.\sincronizar-curriculums.ps1'
```

El escritorio se copia tal cual; Drive usa `rclone sync` y por lo tanto
refleja exactamente la carpeta del repo: si reordenás o borrás archivos, los
viejos desaparecen del respaldo. No agregues archivos a mano en Drive.

## Respaldos

| Ubicación | Ruta |
| --- | --- |
| Repo (GitHub) | `Portfolio/curriculums/` |
| Escritorio | `C:\Users\sebas\Desktop\curriculums` |
| Google Drive | `Mi unidad / curriculums` (cuenta `sebastianbeltranbedoya@gmail.com`) |

## Notas ATS

- Una sola columna, sin tablas, sin cuadros de texto, sin encabezados/pies.
- Secciones con nombres estándar: Perfil, Formación, Experiencia, Habilidades, Proyectos.
- Palabras clave en español e inglés, foto pequeña en el encabezado (no estorba al parser).
- Incluye el título de Técnico en Programación, las 200 horas certificadas,
  el hecho de ser egresado abanderado con el mejor promedio y el link al portfolio.
- Remote de rclone: `gdrive-second`, con client OAuth propio.
