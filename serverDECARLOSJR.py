#Carlos Junior Andrade Alvia - SEXTO SEMESTRE 
from flask import Flask, jsonify, request  # Importamos Flask y utilidades para manejar JSON y solicitudes HTTP
import time  # Importamos time para simular retrasos (time.sleep)

# Creamos una instancia de la aplicación Flask
app = Flask(__name__)

# Simulamos una "base de datos" en memoria con algunos usuarios predefinidos
# Cada usuario es un diccionario con id, nombre y correo electrónico
users_db = {
    1: {"id": 1, "name": "Alice", "email": "alice@example.com"},
    2: {"id": 2, "name": "Bob", "email": "bob@example.com"},
    3: {"id": 3, "name": "Charlie", "email": "charlie@example.com"}
}

# Definimos una ruta para manejar solicitudes GET con un parámetro entero user_id
@app.route('/api/users/<int:user_id>', methods=['GET'])
def get_user(user_id):
    """
    Función que maneja la petición para obtener datos de un usuario específico.
    Parámetros:
        user_id (int): el ID del usuario a buscar, extraído de la URL.
    Retorna:
        JSON con los datos del usuario si se encuentra, o un mensaje de error 404 si no.
    """
    # Imprimimos en consola para seguimiento cuando llega una petición
    print(f"🔵 Servidor: Recibida petición para usuario {user_id}")
    
    # Simulamos un retraso de 2 segundos (por ejemplo, consulta a base de datos real)
    time.sleep(2)
    
    # Intentamos obtener el usuario del diccionario users_db
    user = users_db.get(user_id)
    
    if user:
        # Si el usuario existe, enviamos una respuesta JSON con estado success y los datos
        print(f"🟢 Servidor: Enviando respuesta para usuario {user_id}")
        return jsonify({"status": "success", "data": user})
    else:
        # Si no existe, enviamos un JSON con mensaje de error y código HTTP 404 (No encontrado)
        print(f"🔴 Servidor: Usuario {user_id} no encontrado")
        return jsonify({"status": "error", "message": "User not found"}), 404

# Definimos una ruta para manejar solicitudes POST para crear nuevos usuarios
@app.route('/api/users', methods=['POST'])
def create_user():
    """
    Función que maneja la creación de un nuevo usuario.
    Espera un JSON con campos 'name' y 'email'.
    Retorna:
        JSON con el nuevo usuario creado y código HTTP 201, o error 400 si faltan campos.
    """
    print("🔵 Servidor: Recibida petición para crear usuario")
    
    # Extraemos los datos JSON enviados en el cuerpo de la petición POST
    data = request.get_json()
    
    # Validamos que el JSON contenga los campos obligatorios 'name' y 'email'
    if not data or 'name' not in data or 'email' not in data:
        # Si falta alguno, respondemos con error 400 (Bad Request) y mensaje explicativo
        return jsonify({"status": "error", "message": "Missing required fields"}), 400
    
    # Simulamos un retraso de 1 segundo para el procesamiento (guardar en base de datos)
    time.sleep(1)
    
    # Generamos un nuevo ID para el usuario sumando 1 al ID máximo actual
    # Esto solo funciona porque users_db tiene IDs numéricos y no está vacía
    new_id = max(users_db.keys()) + 1
    
    # Creamos un diccionario con los datos del nuevo usuario
    new_user = {
        "id": new_id,
        "name": data['name'],
        "email": data['email']
    }
    
    # Agregamos el nuevo usuario a la "base de datos"
    users_db[new_id] = new_user
    
    # Imprimimos en consola confirmando la creación exitosa
    print(f"🟢 Servidor: Usuario {new_id} creado exitosamente")
    
    # Retornamos una respuesta JSON con estado success y los datos del usuario creado,
    # junto con el código HTTP 201 que indica "Recurso creado"
    return jsonify({"status": "success", "data": new_user}), 201

# Esta sección se ejecuta solo si este script se ejecuta directamente
if __name__ == '__main__':
    # Imprimimos mensaje para indicar que el servidor está arrancando
    print("🚀 Iniciando servidor síncrono en http://localhost:5000")
    
    # Ejecutamos la aplicación Flask con:
    # - debug=True para autorecargar el servidor y mostrar errores detallados
    # - host='0.0.0.0' para que sea accesible desde cualquier IP en la red local
    # - puerto 5000, que es el puerto por defecto de Flask
    app.run(debug=True, host='0.0.0.0', port=5000)

























# class Vehiculo (object):
#     __instancia = None

#     def __new__(cls):
#         if Vehiculo.__instancia is None:
#             print("creacion del objeto")
#             Vehiculo.__instancia = object.__new__(cls)





# if __name__ == '__main__':
#     v1 =  Vehiculo()
#     v2 = Vehiculo()

#     print( v1 is v2)
#     print( id(v1), id(v2))