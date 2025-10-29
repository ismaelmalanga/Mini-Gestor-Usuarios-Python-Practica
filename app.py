from database import conectar

def agregar_usuario(nombre, email):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO usuarios (nombre, email) VALUES (?, ?)", (nombre, email))
    conn.commit()
    conn.close()
    print("Usuario agregado con éxito!")

def listar_usuarios():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM usuarios")
    for fila in cursor.fetchall():
        print(fila)
    conn.close()

def actualizar_usuario(id, nuevo_nombre, nuevo_email):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("UPDATE usuarios SET nombre=?, email=? WHERE id=?", (nuevo_nombre, nuevo_email, id))
    conn.commit()
    conn.close()
    print("Usuario actualizado.")

def eliminar_usuario(id):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM usuarios WHERE id=?", (id,))
    conn.commit()
    conn.close()
    print("X Usuario eliminado!")

while True:
    print("\n--- Gestor de Usuarios ---")
    print("1. Agregar usuario")
    print("2. Listar usuarios")
    print("3. Actualizar usuario")
    print("4. Eliminar usuario")
    print("5. Salir")

    opcion = input("Elegí una opción: ")

    if opcion == "1":
        nombre = input("Nombre: ")
        email = input("Email: ")
        agregar_usuario(nombre, email)
    elif opcion == "2":
        listar_usuarios()
    elif opcion == "3":
        id = input("ID del usuario a actualizar: ")
        nuevo_nombre = input("Nuevo nombre: ")
        nuevo_email = input("Nuevo email: ")
        actualizar_usuario(id, nuevo_nombre, nuevo_email)
    elif opcion == "4":
        id = input("ID del usuario a eliminar: ")
        eliminar_usuario(id)
    elif opcion == "5":
        print("Saliendo del programa.")
        break
    else:
        print("¡¡Opción no válida!!")
