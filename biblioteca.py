# Sistema de Gestión de Biblioteca Digital
# Autor: Erminia Galeas
# Explicación: Este sistema permite registrar libros, usuarios y gestionar préstamos.

class Libro:
    def __init__(self, titulo, autor, categoria, isbn):
        self.info = (titulo, autor)  # Tupla inmutable
        self.categoria = categoria
        self.isbn = isbn

    def __str__(self):
        return f"{self.info[0]} de {self.info[1]} (Categoría: {self.categoria}, ISBN: {self.isbn})"


class Usuario:
    def __init__(self, nombre, user_id):
        self.nombre = nombre
        self.user_id = user_id
        self.libros_prestados = []  # Lista de libros prestados

    def __str__(self):
        return f"Usuario: {self.nombre} (ID: {self.user_id})"


class Biblioteca:
    def __init__(self):
        self.libros = {}
        self.usuarios = {}
        self.ids_unicos = set()

    # ---- Libros ----
    def agregar_libro(self, libro):
        if libro.isbn not in self.libros:
            self.libros[libro.isbn] = libro
            print("\n--- Libro agregado ---")
            print(libro)
            print("-" * 50)
        else:
            print("\n[Error] Ese ISBN ya existe en la biblioteca.\n")

    def quitar_libro(self, isbn):
        if isbn in self.libros:
            eliminado = self.libros.pop(isbn)
            print("\n--- Libro eliminado ---")
            print(eliminado)
            print("-" * 50)
        else:
            print("\n[Error] No se encontró el libro con ese ISBN.\n")

    # ---- Usuarios ----
    def registrar_usuario(self, usuario):
        if usuario.user_id not in self.ids_unicos:
            self.usuarios[usuario.user_id] = usuario
            self.ids_unicos.add(usuario.user_id)
            print("\n--- Usuario registrado ---")
            print(usuario)
            print("-" * 50)
        else:
            print("\n[Error] El ID ya existe, no se puede registrar.\n")

    def dar_baja_usuario(self, user_id):
        if user_id in self.usuarios:
            eliminado = self.usuarios.pop(user_id)
            self.ids_unicos.remove(user_id)
            print("\n--- Usuario dado de baja ---")
            print(eliminado)
            print("-" * 50)
        else:
            print("\n[Error] No se encontró el usuario.\n")

    # ---- Préstamos ----
    def prestar_libro(self, user_id, isbn):
        if user_id not in self.usuarios:
            print("\n[Error] Usuario no registrado.\n")
            return
        if isbn not in self.libros:
            print("\n[Error] Libro no disponible en biblioteca.\n")
            return

        usuario = self.usuarios[user_id]
        libro = self.libros.pop(isbn)
        usuario.libros_prestados.append(libro)
        print("\n--- Préstamo realizado ---")
        print(f"{libro}\nEntregado a: {usuario.nombre}")
        print("-" * 50)

    def devolver_libro(self, user_id, isbn):
        if user_id not in self.usuarios:
            print("\n[Error] Usuario no registrado.\n")
            return

        usuario = self.usuarios[user_id]
        for libro in usuario.libros_prestados:
            if libro.isbn == isbn:
                usuario.libros_prestados.remove(libro)
                self.libros[isbn] = libro
                print("\n--- Libro devuelto ---")
                print(libro)
                print("-" * 50)
                return
        print("\n[Error] El usuario no tiene ese libro en préstamo.\n")

    # ---- Búsquedas ----
    def buscar_por_titulo(self, titulo):
        return [libro for libro in self.libros.values() if libro.info[0].lower() == titulo.lower()]

    def buscar_por_autor(self, autor):
        return [libro for libro in self.libros.values() if libro.info[1].lower() == autor.lower()]

    def buscar_por_categoria(self, categoria):
        return [libro for libro in self.libros.values() if libro.categoria.lower() == categoria.lower()]

    # ---- Listar libros prestados ----
    def listar_libros_prestados(self, user_id):
        if user_id in self.usuarios:
            usuario = self.usuarios[user_id]
            if usuario.libros_prestados:
                print(f"\n--- Libros prestados a {usuario.nombre} ---")
                for libro in usuario.libros_prestados:
                    print(f"- {libro}")
                print("-" * 50)
            else:
                print(f"\n{usuario.nombre} no tiene libros prestados.\n")
        else:
            print("\n[Error] Usuario no registrado.\n")


# ---------------------------
# Pruebas del sistema
# ---------------------------
if __name__ == "__main__":
    print("\n=== SISTEMA DE BIBLIOTECA DIGITAL ===")

    # Crear biblioteca
    biblio = Biblioteca()

    # Crear libros
    libro1 = Libro("Cien años de soledad", "Gabriel García Márquez", "Novela", "12345")
    libro2 = Libro("El Principito", "Antoine de Saint-Exupéry", "Infantil", "67890")

    # Agregar libros
    biblio.agregar_libro(libro1)
    biblio.agregar_libro(libro2)

    # Registrar usuarios
    usuario1 = Usuario("Carmita", "U001")
    usuario2 = Usuario("Luis", "U002")
    biblio.registrar_usuario(usuario1)
    biblio.registrar_usuario(usuario2)

    # Prestar libro
    biblio.prestar_libro("U001", "12345")

    # Listar préstamos
    biblio.listar_libros_prestados("U001")

    # Devolver libro
    biblio.devolver_libro("U001", "12345")

    # Buscar libros
    print("\n--- Resultado de búsqueda por autor 'Gabriel García Márquez' ---")
    print(biblio.buscar_por_autor("Gabriel García Márquez"))
    print("=" * 50)
