# EGEL Civil: tarjetas y exámenes

App web para estudiar el **EGEL Plus de Ingeniería Civil (CENEVAL)** desde el teléfono.

- **Tarjetas con repaso espaciado**: calificas cada tarjeta (Otra vez, Difícil, Bien, Fácil) y la app decide cuándo volver a mostrarla. Hasta 20 nuevas por día.
- **Exámenes de repaso** con preguntas de 3 opciones, como el examen real. Simulacro con el peso de cada subárea (141 reactivos), o examen por área o subárea, con cronómetro de 2.5 min por pregunta.
- **Resultados** por área, temas a reforzar, explicación de cada respuesta y repetición de las falladas.
- Organizada según la *Guía para el sustentante EGEL Plus ICIVIL* (diciembre 2026): 4 áreas y 13 subáreas.
- Funciona sin internet una vez instalada. El progreso se guarda en el teléfono.
- **Pasar el avance a otro aparato**: en Progreso, toca *Exportar avance* (descarga un archivo `egel-avance-….json`), pásalo al otro aparato y ahí toca *Importar avance*. Puedes juntarlo con lo que ya tenías o reemplazarlo.

## Instalar en Android

1. Abre la página de GitHub Pages del repositorio en Chrome.
2. Menú ⋮ → **Instalar app** (o "Agregar a pantalla principal").

## Estructura

| Archivo | Qué es |
|---|---|
| `src/bank.js` | Banco de tarjetas (`CARDS`) y preguntas (`QS`), con áreas y subáreas oficiales |
| `src/app.html` | La app (HTML, CSS y JS) |
| `build.py` | Junta los dos en `index.html` |
| `index.html` | La app lista para usar (generada) |
| `sw.js`, `manifest.webmanifest`, `icon-*.png` | Lo necesario para instalarla y usarla sin internet |

## Agregar preguntas

Edita `src/bank.js`, corre `python3 build.py` y sube el cambio. Sube también `VERSION` en `sw.js` para que el teléfono descargue la nueva versión.

Formato de pregunta: `[id, subárea, tema, pregunta, [3 opciones], índice de la correcta, explicación]`.
