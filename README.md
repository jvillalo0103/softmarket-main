# Refactorización y Buenas Prácticas en SoftMarket

Este repositorio contiene una propuesta de refactorización y adopción de buenas prácticas de ingeniería de software para la empresa SoftMarket S.A., como parte de un ejercicio académico.

## Contexto

SoftMarket ha enfrentado problemas como:
- Duplicación de código entre módulos.
- Falta de control de versiones y revisión de código.
- Ausencia de principios SOLID y pruebas automatizadas.
- Mantenimiento costoso y lento, con aumento de errores en producción.

El objetivo de este proyecto es mejorar la calidad, mantenibilidad y escalabilidad del software.

## Flujo de trabajo con Git

- `main`: Rama de código estable y listo para producción.
- `develop`: Rama de integración donde se agregan nuevas funcionalidades antes de pasar a producción.
- `feature/<nombre>`: Ramas para desarrollar nuevas características.
- `hotfix/<nombre>`: Ramas para corregir errores urgentes en producción.

Todos los cambios deben pasar por revisiones de código (Pull Request) y cumplir con normas de commits y pruebas automáticas.

## Principios y buenas prácticas aplicadas

- Principios SOLID en el diseño de módulos y clases.
- Pruebas unitarias y documentación técnica.
- Integración continua para asegurar calidad en cada cambio.
- Lineamientos de estilo de código y control de calidad.

## Estructura del repositorio

- `/src`: Código fuente.
- `/tests`: Pruebas automatizadas.
- `README.md`: Archivo de documentación general y explicación del flujo de trabajo.

---

Este archivo se irá actualizando conforme se avance en la propuesta y desarrollo del proyecto.
