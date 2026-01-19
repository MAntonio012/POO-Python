# ============================================
# Tarea: Aplicación de Conceptos de POO en Python
# Autor: Miguel
# ============================================

# -------- CLASE BASE --------
class Persona:
    """
    Clase base que representa a una persona.
    Aquí se aplican los conceptos de:
    - Definición de clase
    - Encapsulación
    """

    def __init__(self, nombre, edad):
        # Atributo público
        self.nombre = nombre

        # Atributo privado (Encapsulación)
        self.__edad = edad

    # Método público
    def presentarse(self):
        return f"Hola, mi nombre es {self.nombre}."

    # Método getter para acceder al atributo privado
    def get_edad(self):
        return self.__edad

    # Método setter para modificar el atributo privado
    def set_edad(self, nueva_edad):
        if nueva_edad > 0:
            self.__edad = nueva_edad
        else:
            print("La edad debe ser mayor a 0")


# -------- CLASE DERIVADA --------
class Estudiante(Persona):
    """
    Clase derivada que hereda de Persona.
    Aquí se aplican los conceptos de:
    - Herencia
    - Polimorfismo
    """

    def __init__(self, nombre, edad, carrera):
        # Llamamos al constructor de la clase base
        super().__init__(nombre, edad)
        self.carrera = carrera

    # Polimorfismo: sobrescribimos el método presentarse
    def presentarse(self):
        return f"Hola, soy {self.nombre} y estudio la carrera de {self.carrera}."


# -------- PROGRAMA PRINCIPAL --------
# Creación de objetos (instancias de clases)

persona1 = Persona("Carlos", 40)
estudiante1 = Estudiante("Miguel", 20, "Ingeniería en Tegnologias de la Informacion")

# Uso de métodos
print(persona1.presentarse())
print(f"Edad: {persona1.get_edad()}")

print("--------------------------------")

print(estudiante1.presentarse())
print(f"Edad: {estudiante1.get_edad()}")

# Modificando un atributo encapsulado
estudiante1.set_edad(21)
print(f"Nueva edad del estudiante: {estudiante1.get_edad()}")