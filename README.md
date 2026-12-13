# Monitor de Consumo Eléctrico y Fotovoltaico (Madrid & Mascaraque)

Aplicación web estática y dinámica lista para publicar en **GitHub Pages**, construida con HTML5, Tailwind CSS, Chart.js y SheetJS.

## Archivos incluidos
- `index.html`: Interfaz web completa con filtros multi-criterio, tarjetas de acumulados (kWh consumidos, kWh excedentes exportados, € acumulados), gráficos interactivos y exportación a CSV.
- `data.json`: Base de datos optimizada extraída directamente de tus dos Excel (`66.799` registros horarios reales entre 2022 y diciembre de 2026).
- `update_data.py`: Script en Python por si quieres regenerar `data.json` en local a partir de nuevos Excel.

## Cómo subirlo a GitHub Pages
1. Crea un repositorio en GitHub (por ejemplo `consumo-electrico`).
2. Sube los archivos `index.html` y `data.json` a la raíz del repositorio.
3. Ve a **Settings → Pages**, selecciona la rama `main` y carpeta `/ (root)` y guarda.
4. En unos segundos tendrás tu URL pública activa (`https://tu-usuario.github.io/consumo-electrico/`).

## Cómo actualizar los datos en el futuro
Tienes dos formas:
1. **Directamente desde la web:** Pulsa el botón **"Actualizar desde Excel (.xlsx)"** en la esquina superior derecha y selecciona tus nuevos archivos `WEBCONSUMOMadrid.xlsx` y `WEBCONSUMOMASCARAQUE.xlsx` (se procesan en tu navegador sin subirlos a ningún servidor).
2. **Actualizando `data.json` en GitHub:** Ejecuta `python update_data.py` en la misma carpeta donde tengas los Excel actualizados y sube el nuevo `data.json` a GitHub.
