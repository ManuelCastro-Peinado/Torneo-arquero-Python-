import random
import statistics
import string

# -------- CLASE ARQUERO --------

class Arquero:

    def __init__(self, nombre, edad, punteria):
        self.set_nombre(nombre)
        self.set_edad(edad)
        self.set_punteria(punteria)
        self._puntos = []


    def get_nombre(self):
        return self._nombre

    def set_nombre(self, nombre):
        if not nombre.strip():
            raise ValueError("El nombre no puede estar vacío.")
        if any(c not in string.ascii_letters + " -" for c in nombre):
            raise ValueError("El nombre contiene caracteres inválidos.")
        self._nombre = nombre


    def get_edad(self):
        return self._edad

    def set_edad(self, edad):
        if edad <= 0:
            raise ValueError("La edad debe ser un número positivo.")
        self._edad = edad


    def get_punteria(self):
        return self._punteria

    def set_punteria(self, punteria):
        if not (0 <= punteria <= 10):
            raise ValueError("La puntería debe estar entre 0 y 10.")
        self._punteria = punteria


    def get_puntos(self):
        return self._puntos


    def puntuar(self, puntos):
        self._puntos.append(puntos)


    def guardar(self):
        with open(self._nombre + ".txt", "w") as f:
            f.write(self._nombre + "\n")
            f.write(str(self._edad) + "\n")
            f.write(str(self._punteria))


# -------- CLASE TORNEO --------

class Torneo:

    def __init__(self, nombre, participantes, rondas):

        if not nombre.strip():
            raise ValueError("El nombre del torneo no puede estar vacío.")
        if any(c not in string.ascii_letters + string.digits + " -" for c in nombre):
            raise ValueError("El nombre del torneo contiene caracteres inválidos.")
        self.nombre = nombre

        if participantes <= 0:
            raise ValueError("El número de participantes debe ser positivo.")
        if rondas <= 0:
            raise ValueError("El número de rondas debe ser positivo.")
        self.participantes = participantes
        self.rondas = rondas

    def guardar(self):
        try:
            with open(self.nombre + ".txt", "w") as f:
                f.write(self.nombre + "\n")
                f.write(str(self.participantes) + "\n")
                f.write(str(self.rondas))
        except Exception as e:
            print(f"Error al guardar torneo {self.nombre}: {e}")


# -------- FUNCIONES DE CARGA --------

def cargar_arquero(nombre):
    try:
        with open(nombre + ".txt") as f:
            nombre = f.readline().strip()
            edad = int(f.readline())
            punteria = int(f.readline())
        return Arquero(nombre, edad, punteria)
    except FileNotFoundError:
        print(f"No se encontró el archivo del arquero: {nombre}.txt")
        return None
    except Exception as e:
        print(f"Error al cargar arquero {nombre}: {e}")
        return None


def cargar_torneo(nombre):
    try:
        with open(nombre + ".txt") as f:
            nombre = f.readline().strip()
            participantes = int(f.readline())
            rondas = int(f.readline())
        return Torneo(nombre, participantes, rondas)
    except FileNotFoundError:
        print(f"No se encontró el archivo del torneo: {nombre}.txt")
        return None
    except Exception as e:
        print(f"Error al cargar torneo {nombre}: {e}")
        return None


# -------- CREAR TORNEO (INSERTAR DATOS) --------

print("CREAR TORNEO")

nombre = input("Nombre torneo: ")
participantes = int(input("Participantes: "))
rondas = int(input("Rondas: "))

torneo = Torneo(nombre, participantes, rondas)
torneo.guardar()

for i in range(participantes):

    print("Participante", i + 1)

    nombre = input("Nombre: ")
    edad = int(input("Edad: "))
    punteria = int(input("Punteria (0-10): "))

    arquero = Arquero(nombre, edad, punteria)
    arquero.guardar()


# -------- SIMULAR TORNEO --------

print("\nSIMULAR TORNEO")

nombre = input("Nombre del torneo: ")
torneo = cargar_torneo(nombre)

arqueros = []

for i in range(torneo.participantes):
    nombre = input("Nombre participante: ")
    arqueros.append(cargar_arquero(nombre))

# -------- RONDAS --------

for r in range(torneo.rondas):

    print("\nRonda", r + 1)

    mejor = None
    mejor_puntos = -1

    for a in arqueros:

        puntos = random.randint(0, 20) + a.get_punteria()
        a.puntuar(puntos)

        if puntos > mejor_puntos:
            mejor_puntos = puntos
            mejor = a

    print("Mejor ronda:", mejor.get_nombre(), mejor_puntos)

    lider = None
    max_total = -1

    for a in arqueros:

        total = sum(a.get_puntos())

        if total > max_total:
            max_total = total
            lider = a

    print("Cabeza torneo:", lider.get_nombre(), max_total)


# -------- RESULTADOS --------

print("\nRESULTADOS")

ganador = None
peor = None

max_total = -1
min_total = 9999

for a in arqueros:

    total = sum(a.get_puntos())

    if total > max_total:
        max_total = total
        ganador = a

    if total < min_total:
        min_total = total
        peor = a

print("Torneo:", torneo.nombre)
print("Rondas:", torneo.rondas)
print("Vencedor:", ganador.get_nombre())
print("Ultimo:", peor.get_nombre())


# -------- ESTADISTICAS --------

for a in arqueros:

    puntos = a.get_puntos() 
    total = sum(puntos)

    print("\n", a.get_nombre())
    print("Total:", total)
    print("Media:", round(statistics.mean(puntos), 1))
    print("Maxima:", max(puntos))
    print("Minima:", min(puntos))