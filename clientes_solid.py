from abc import ABC, abstractmethod

# SRP: Clase para datos del cliente
class Cliente:
    def __init__(self, nombre, email):
        self.nombre = nombre
        self.email = email

# OCP: Clases abiertas para extensión
class ClienteVIP(Cliente):
    def get_descuento(self):
        return 0.2

class ClienteRegular(Cliente):
    def get_descuento(self):
        return 0.1

# ISP: Interfaces específicas
class IClienteRepository(ABC):
    @abstractmethod
    def agregar_cliente(self, cliente): pass

    @abstractmethod
    def obtener_cliente(self, id): pass

# DIP: Implementación concreta depende de la abstracción
class ClienteRepository(IClienteRepository):
    def agregar_cliente(self, cliente):
        # Lógica para guardar cliente
        print(f"Cliente {cliente.nombre} agregado.")

    def obtener_cliente(self, id):
        # Lógica para obtener cliente
        print(f"Obteniendo cliente con id {id}")

class ClienteService:
    def __init__(self, repo: IClienteRepository):
        self.repo = repo

    def registrar_cliente(self, cliente: Cliente):
        self.repo.agregar_cliente(cliente)

# Ejemplo de uso
if __name__ == "__main__":
    repo = ClienteRepository()
    servicio = ClienteService(repo)
    cliente = ClienteVIP("Ana", "ana@email.com")
    servicio.registrar_cliente(cliente)