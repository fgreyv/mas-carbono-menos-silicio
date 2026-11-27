# Cómo contribuir

¡Gracias por tu interés en *Más Carbono, Menos Silicio*! Este repositorio publica una **obra de autor**, por lo que las contribuciones funcionan distinto a un proyecto de software.

## Lo que sí es bienvenido

### Erratas
Errores ortográficos, de tipeo, enlaces rotos, referencias bibliográficas incompletas o **diferencias entre esta edición digital y el PDF original** (por ejemplo, una figura, tabla o nota al pie que no se convirtió bien).

1. Revisa que la errata no haya sido [reportada antes](https://github.com/fgreyv/mas-carbono-menos-silicio/issues?q=label%3Aerrata).
2. Abre un *issue* con la plantilla **[Errata](https://github.com/fgreyv/mas-carbono-menos-silicio/issues/new?template=errata.yml)** indicando capítulo, sección, el texto actual y la corrección propuesta.

### Sugerencias
Comentarios sobre el modelo Kolm3na, propuestas de mejora del sitio, del formato PDF/EPUB o de la accesibilidad: usa la plantilla **[Sugerencia](https://github.com/fgreyv/mas-carbono-menos-silicio/issues/new?template=sugerencia.yml)**.

## Lo que no se acepta
- Cambios de redacción, estilo o contenido del texto del autor sin su aprobación expresa.
- Traducciones o versiones derivadas sin autorización (ver [LICENSE](LICENSE)).

## Pull requests
Solo para correcciones de erratas confirmadas en un *issue* o mejoras técnicas del sitio/compilación. Antes de enviar:

```bash
pip install -r requirements.txt
mkdocs build --strict
```

Mantén los cambios pequeños, un tema por *pull request*, y referencia el *issue* (`Corrige #123`). El autor revisa y aprueba todos los cambios.

## Convenciones del texto
- Un archivo Markdown por capítulo en `docs/`, con el título original del autor como `#` y las secciones como `##`.
- Las notas al pie usan la sintaxis `[^n]` y se definen al final del capítulo.
- Las figuras viven en `docs/assets/img/` y conservan la leyenda original.

Al participar aceptas el [Código de conducta](CODE_OF_CONDUCT.md).
