\# Informe Técnico — Refactorizando el Caos en SoftMarket



\## 1. Diagnóstico del Problema



\### Principales problemas identificados:

\- \*\*Duplicación de código\*\* entre módulos, dificultando el mantenimiento.

\- \*\*Falta de arquitectura y diseño\*\*: No hay principios ni patrones definidos (como SOLID).

\- \*\*Problemas de versionamiento y colaboración\*\*: No existe flujo de trabajo con Git, revisiones de código ausentes.

\- \*\*Riesgos en calidad de software\*\*: Mantenimiento costoso, errores en producción aumentan, poca documentación y sin pruebas unitarias.



\## 2. Propuesta de Solución



\### Estrategia de Versionamiento con Git



\- Modelo de ramas:

&nbsp; - `main`: código estable.

&nbsp; - `feature/<nombre>`: nuevas funcionalidades.

&nbsp; - `fix/<nombre>`: corrección de errores.

\- Normas de commits: Mensajes claros (`feat:`, `fix:`, `docs:`).

\- Uso obligatorio de Pull Requests, con al menos una revisión antes de mezclar cambios.



\### Aplicación de Principios SOLID



\*\*Ejemplo: Gestión de Clientes (pseudocódigo/Python)\*\*

```python

from abc import ABC, abstractmethod



\# SRP: Clase solo para datos básicos del cliente

class Cliente:

&nbsp;   def \_\_init\_\_(self, nombre, email):

&nbsp;       self.nombre = nombre

&nbsp;       self.email = email



\# OCP: Permite extensión sin modificar la base

class ClienteVIP(Cliente):

&nbsp;   def get\_descuento(self):

&nbsp;       return 0.2



class ClienteRegular(Cliente):

&nbsp;   def get\_descuento(self):

&nbsp;       return 0.1



\# ISP: Interfaces específicas

class IClienteRepository(ABC):

&nbsp;   @abstractmethod

&nbsp;   def agregar\_cliente(self, cliente): pass

&nbsp;   @abstractmethod

&nbsp;   def obtener\_cliente(self, id): pass



\# DIP: Depender de abstracciones

class ClienteRepository(IClienteRepository):

&nbsp;   def agregar\_cliente(self, cliente): pass

&nbsp;   def obtener\_cliente(self, id): pass



class ClienteService:

&nbsp;   def \_\_init\_\_(self, repo: IClienteRepository):

&nbsp;       self.repo = repo

&nbsp;   def registrar\_cliente(self, cliente: Cliente):

&nbsp;       self.repo.agregar\_cliente(cliente)

```



\### Buenas Prácticas Complementarias



\- Convenciones de estilo (PEP8, flake8).

\- Pruebas unitarias para cada módulo.

\- Documentación clara en README y en el código.

\- Integración continua y control de calidad.



\## 3. Ejemplo de Código Refactorizado



Puedes ver el archivo `clientes\_solid.py` en el repositorio para el ejemplo concreto.



---



\*El presente informe resume el diagnóstico, la propuesta y la refactorización solicitada.\*

