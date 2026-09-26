# RoomBeast — sitio web (netlify-roombeast-v3)

Sitio estático de RoomBeast. Repo: https://github.com/jc485/roombeast-web · Netlify site: `glowing-basbousa-295f63`.

## Cómo editar y publicar

1. Editá el contenido en el `.py` o en los HTML según corresponda (ver "Tracking" abajo).
2. Commit + push:
   ```bash
   git add -A
   git commit -m "descripción del cambio"
   git push
   ```
3. Netlify deploya solo en cada push a `main` (CI/CD). No más drag-and-drop.

> Si todavía no está conectado el repo en Netlify: Site configuration → Build & deploy → Continuous deployment → Link repository → `jc485/roombeast-web`, branch `main`, publish directory = raíz.

## Tracking de conversiones Google Ads — LEER ANTES DE TOCAR

- Cuenta: `AW-18156372116`. Acción de conversión: **RoomBeast - Form Submit** (valor USD50).
- **Label correcto:** `AW-18156372116/XbqVCMiH3LEcEJSB0dFD`
  - Es `…3LEc…` con **E**. El typo histórico era `…3LPc…` con **P**, que rompía el registro en silencio (Google lo marca "Inactiva" y "Páginas web" vacío).
- El gtag + el evento de conversión viven **dentro de la plantilla `_build_subpages.py`** (en el `<head>` de la función `page()`). **No editar el label a mano en los HTML generados.**
- Las landing `soy-agencia.html`, `soy-empresa.html`, `soy-hotel.html`, `integraciones.html` se **generan** con:
  ```bash
  python3 _build_subpages.py
  ```
  El evento dispara cuando el formulario embebido de HubSpot emite `onFormSubmitted`.

### Por qué el fix "se perdía" antes
El snippet de tracking no estaba en la plantilla; se pegaba a mano sobre el HTML generado, así que cada rebuild lo borraba y al re-agregarlo volvía el typo. Ahora vive en la plantilla → toda regeneración lo incluye correcto.

### ⚠ Drift de CSS pendiente
Las landing actualmente deployadas NO se generaron con la versión actual de `_build_subpages.py` (el CSS se toma de `index.html`, que evolucionó). Si corrés `python3 _build_subpages.py` hoy, traerá ~380 líneas de CSS más nuevo desde el home. Revisá el `git diff` antes de pushear para confirmar que el diseño te gusta.

## Verificar que el tracking funciona
Tras un deploy, hacé un envío de prueba del form en cualquier `soy-*` con Tag Assistant abierto, o revisá en DevTools → Network que salga una request a `googleadservices.com/pagead/conversion/18156372116/...` con `label=XbqVCMiH3LEcEJSB0dFD` y HTTP 200. En Google Ads la acción pasa de "Inactiva" a "Registrando conversiones" en ~24-48h.

## Seguridad
No pegar tokens de GitHub en chats ni dejarlos en el historial de terminal. Para push sin password: `git config --global credential.helper osxkeychain` (ya activo) y meté el token una sola vez.
