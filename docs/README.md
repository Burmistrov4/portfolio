# Documentación Técnica Centralizada

Este directorio consolida los artefactos de documentación del proyecto:

| Área | Tecnología | Ubicación |
| :--- | :--- | :--- |
| **Arquitectura visual** | Diagramas vectoriales SVG y fuentes editables | `docs/architecture/` y `public/diagrams/` |
| **Currículum ATS** | HTML + Chromium (diseño del CV oficial): `python docs/cv/ats/build_cv.py` regenera `public/cv/*.pdf`. Los YAML de `rendercv` en `docs/cv/` quedan como versión alternativa | `docs/cv/ats/` y `public/cv/` |
| **Fichas de proyectos** | TypeScript tipado (`ProjectDetail`) | `lib/project-details.ts` |
| **Reglas de calidad** | ESLint + TypeScript `strict` | `.eslintrc.json`, `tsconfig.json` |
