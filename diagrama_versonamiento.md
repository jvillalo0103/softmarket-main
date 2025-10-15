```mermaid

flowchart TD

&nbsp;   A\[main] --> B\[feature/nueva-funcionalidad]

&nbsp;   A --> C\[fix/bug-correccion]

&nbsp;   B --> D\[Pull Request]

&nbsp;   C --> D

&nbsp;   D --> A

```

\- \*\*main:\*\* Rama estable.

\- \*\*feature/\*\*: Para nuevas funcionalidades.

\- \*\*fix/\*\*: Para corrección de errores.

\- \*\*Pull Request:\*\* Todo cambio se revisa antes de integrarse a main.

