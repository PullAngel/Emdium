# Emdium

<img src="assets/icon/emdium.svg" alt="Icono de Emdium: una bóveda verde con una E" width="96">

**Secure Markdown Study Vault · Bóveda Markdown segura para estudiar**

*Open any note. Run nothing.*

Emdium es una aplicación nativa para leer, editar y estudiar Markdown: apuntes,
bóvedas de Obsidian y documentos producidos por IA. Trata cada `.md` como lo que
es, contenido que no controlas. El nombre viene de Markdown como *medium*: un
medio para leer, escribir y pensar.

[![Validación Windows y Linux](https://github.com/PullAngel/Emdium/actions/workflows/ci.yml/badge.svg)](https://github.com/PullAngel/Emdium/actions/workflows/ci.yml)
[![Licencia PolyForm Noncommercial 1.0.0](https://img.shields.io/badge/licencia-PolyForm%20Noncommercial%201.0.0-blue)](LICENSE)

[Estado](docs/project-dashboard.md) · [Arquitectura](docs/architecture.md) ·
[Modelo de amenazas](docs/threat-model.md) · [Pruebas](docs/testing.md) ·
[Roadmap](docs/roadmap.md)

## Cinco pilares

### 1. Fidelidad al documento original

No es un editor que abre un `.md`, lo transforma y lo vuelve a escribir a su
manera. Trabaja sobre la fuente y conserva Unicode, BOM, saltos de línea y la
sintaxis que no conoce. Importa para quien mantiene documentación, repositorios
y notas.

### 2. Obsidian sin depender de Obsidian

Abre bóvedas existentes como carpetas locales y entiende wikilinks, aliases,
backlinks y callouts. Sin API, cuenta, plugin ni migración, y sin escribir en
`.obsidian`. Quedan límites de compatibilidad en desarrollo.

### 3. Seguridad por diseño

Rust, sin WebView, DOM ni JavaScript para mostrar documentos. El HTML
desconocido queda inerte, los recursos remotos no se cargan solos y los enlaces
locales pasan por una política de acceso delimitada. Los límites conocidos están
[más abajo](#seguridad-con-evidencia).

### 4. Lectura y estudio, no solo edición

Anotaciones, subrayados, marcas de libro con tipo, preguntas plegables, estados
de aprendizaje y plantillas Markdown para estudiar. Parte de estas herramientas
ya funciona y otras todavía necesitan QA o desarrollo.

### 5. Una aplicación deliberadamente ligera

Nativa, offline, sin telemetría ni servicios de IA incorporados, con una
interfaz de papel y tinta en modo día y noche.

## Qué puedes hacer hoy

- Leer Markdown con encabezados, listas, tareas, tablas, citas, código y formato
  inline; alternar entre lectura, fuente editable y comparación fuente/vista.
- Escribir con ayudas de formato reversibles y menús de bloques, encabezados,
  listas, enlaces y tablas.
- Mantener varias pestañas, dividir la ventana entre documentos y mover pestañas
  entre ventanas.
- Guardar con detección de conflictos externos y recuperar ediciones locales
  tras un cierre inesperado.
- Navegar una carpeta autorizada: árbol de notas, índice, búsqueda y backlinks.
- Subrayar y dejar marcas de estudio que viajan dentro del propio `.md`, y
  exportar a PDF.

**Estado: en desarrollo, sin release estable.** La base es funcional, pero sigue
pendiente el QA manual sistemático, la accesibilidad completa y la validación
de plataformas. La comparación entre versiones,
exportación DOCX y paquetes de distribución todavía están pendientes.
El [catálogo de funciones](docs/features.md) distingue lo implementado, lo
parcial y lo planificado.

## Seguridad con evidencia

Los documentos se consideran entradas no confiables. Las decisiones se pueden
revisar desde el riesgo hasta el código y las pruebas:

| Riesgo | Control implementado | Dónde revisarlo |
| --- | --- | --- |
| Contenido activo y recursos remotos | Render nativo sin WebView, DOM ni JavaScript; apertura y render sin red implícita; HTML desconocido visible e inerte. | [Política de contenido](docs/security.md), [modelo de amenazas](docs/threat-model.md) |
| Acceso a archivos desde una nota | Raíz de carpeta concedida explícitamente y validación VFS de los destinos secundarios; rechazo de escapes y rutas no autorizadas. | [VFS](src/vfs.rs), [conectividad](docs/connectivity.md), [bóveda adversarial](tests/fixtures/obsidian-vault/hostil.md) |
| Pérdida o corrupción de documentos | Ediciones sobre la fuente, guardado atómico, comprobación de cambios externos y recuperación explícita. | [Archivos](src/files.rs), [editor](src/editor.rs), [matriz de pruebas](docs/test-matrix.md) |
| Agotamiento de recursos | Límites de entrada, profundidad, bloques e imágenes; degradación visible a texto inerte e índice de carpeta acotado y cancelable. | [Límites](src/limits.rs), [workspace](src/workspace.rs), [presupuesto](docs/budget.md) |
| Dependencias y procedencia | Lockfile versionado, SBOM CycloneDX regenerable y registro de revisiones de dependencias. | [SBOM](sbom.cdx.json), [cadena de suministro](docs/dependencies.md) |

Estos controles no equivalen a una auditoría independiente ni a una garantía
de seguridad. Entre los riesgos abiertos están las carreras entre comprobación
y uso de rutas (TOCTOU) y la validación específica por plataforma. La
recuperación guarda copias temporales **sin cifrar** en el perfil local y puede
desactivarse. Consulta [seguridad](docs/security.md) y [riesgos y deuda](docs/project-dashboard.md)
para evaluar los límites actuales. Los reportes sensibles siguen [SECURITY.md](SECURITY.md).

## Antes se llamaba Visor MD

Las anotaciones, los ajustes y las copias de recuperación creados con el nombre
anterior se siguen leyendo.

## Probar desde el código

En Windows se necesita Rust estable con toolchain MSVC y las herramientas de
compilación de Visual C++. Desde PowerShell:

```powershell
git clone https://github.com/PullAngel/Emdium.git
cd Emdium
cargo build --locked --release
& .\target\release\emdium.exe .\tests\fixtures\sprint1-visual.md
```

En Linux, los paquetes nativos de compilación y los comandos validados están en
el [workflow de CI](.github/workflows/ci.yml). La ejecución visual en Linux aún
requiere QA de plataforma.

`F2` alterna lectura y edición; `F3` compara fuente y vista;
`Ctrl+Shift+P` abre las acciones disponibles. Para evaluar guardado y recuperación,
usa copias de tus documentos y el [checklist de QA](docs/manual-qa-v2.md).

La compilación release optimiza tamaño con LTO y puede tardar: no representa el
tiempo de apertura del ejecutable ya compilado. El build Windows compilado el 10 de diciembre de 2026 mide **3,81 MiB**; el objetivo
deseado es menos de 8 MB. La medición, hash y límites de comparación están en
[presupuesto](docs/budget.md).

## Cómo se verifica

La suite local del 10 de diciembre de 2026 pasa **591 pruebas** (2 omitidas) y
Clippy estricto. Incluye regresiones de Unicode/CRLF, undo/redo, conflictos de
archivos, resultados asíncronos antiguos, rutas hostiles y límites de recursos.
El estado actual de los jobs de Windows y Linux se consulta en
[Actions](https://github.com/PullAngel/Emdium/actions/workflows/ci.yml).

Para reproducir el gate local de Windows:

```powershell
.\scripts\check.ps1
```

Comprueba formato, Clippy, pruebas, SBOM, enlaces de documentación y build
release. La [estrategia de QA](docs/testing.md) separa esa evidencia de las
pruebas manuales de interacción, DPI, accesibilidad y compatibilidad. Fuzzing y
auditoría de release siguen pendientes; no se presentan como controles cerrados.

La pila es Rust, `winit`, `softbuffer`, `tiny-skia`, `parley`, `swash` y `comrak`.
Las decisiones y sus compromisos están en [arquitectura](docs/architecture.md)
y [ADRs](docs/decisions.md). La [documentación](docs/README.md) ofrece rutas de
lectura por tema.

## Autoría y dirección

Proyecto personal de **PullAngel**, estudiante de redes y
ciberseguridad. Su aportación central es la dirección de producto: definir
necesidades, priorizar seguridad y UX, evaluar alternativas y revisar el
comportamiento mediante QA manual.

La implementación se desarrolla con asistencia de IA. La aportación humana se
evalúa a través de requisitos, decisiones justificadas, revisión de riesgos y
feedback de uso. El repositorio conserva regresiones y mediciones revisables
para acompañar ese trabajo y el aprendizaje de seguridad aplicada.

## Contribuir

Consulta [CONTRIBUTING.md](CONTRIBUTING.md) para proponer cambios y reproducir
las verificaciones. Código fuente público bajo la [PolyForm Noncommercial
License 1.0.0](LICENSE): se puede leer, estudiar y modificar para uso no
comercial. Las fuentes embebidas conservan sus
[licencias y procedencia](assets/fonts/README.md).
