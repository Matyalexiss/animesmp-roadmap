# AnimeSMP (`jujutsukit`) — Cronograma & Checklist en Vivo

Panel interactivo y 100% editable para seguir el progreso de desarrollo, bugs, reworks, dimensiones, ítems, bosses y arte de **AnimeSMP**.

## Publicar en vivo con GitHub Pages

1. Crea un repositorio vacío en GitHub llamado **`animesmp-roadmap`** (público, sin README).
2. Desde esta carpeta (`roadmap-site`), sube el repositorio:
   ```powershell
   git remote add origin https://github.com/Matyalexiss/animesmp-roadmap.git
   git push -u origin main
   ```
3. En GitHub ve a **Settings → Pages**:
   - **Source:** `Deploy from a branch`
   - **Branch:** `main` / `/ (root)`
   - Guarda y en ~1 minuto estará en vivo en:
     **`https://matyalexiss.github.io/animesmp-roadmap/`**

## Cómo actualizarlo en vivo para todo el equipo

- Cualquier persona con el enlace verá automáticamente la última versión de `data.json` (con recarga automática cada 60s o con el botón **Actualizar**).
- Para editar y publicar cambios directamente desde la web con 1 clic (**Publicar en vivo**):
  1. Crea un **Fine-grained Personal Access Token** en GitHub (`Settings → Developer settings → Personal access tokens → Fine-grained tokens`) con permiso **Contents: Read and write** solo sobre el repo `animesmp-roadmap`.
  2. En la web, haz clic en **Config Sync**, ingresa `Matyalexiss`, `animesmp-roadmap`, `main` y pega tu token (se guarda únicamente en el `localStorage` de tu navegador).
  3. Agrega, edita o marca tareas y pulsa **Publicar en vivo**: se actualizará `data.json` en GitHub y todos verán los cambios al instante.
