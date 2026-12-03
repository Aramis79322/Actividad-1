# Materia: Laboratorio de Programación (LPR)
# E.E.S.T. N° 1
# Curso: Grupo A
# Profesor: Yamil Ganduglia
# Estudiante: Aramis Demaria
# Archivo: calculadoraEdad.py
# Objetivo: Calcular la edad exacta validando el calendario real.

def es_bisiesto(anio):
    return (anio % 4 == 0 and anio % 100 != 0) or (anio % 400 == 0)


def es_fecha_valida(dia, mes, anio):
    if anio < 1900 or anio > 2026:
        return False
    if mes < 1 or mes > 12:
        return False
    if dia < 1 or dia > 31:
        return False
    if mes in [4, 6, 9, 11] and dia > 30:
        return False
    if mes == 2:
        limite = 29 if es_bisiesto(anio) else 28
        if dia > limite:
            return False
    return True


# Código principal
print("=" * 53)
print(" CALCULADORA DE EDAD")
print(" Estudiante: Aramis Demaria")
print(" Escuela: E.E.S.T N° 1")
print(" Profesor: Yamil Ganduglia")
print(" Grupo: A")
print("=" * 53)

try:
    dia_n = int(input("Ingrese Día de nacimiento: "))
    mes_n = int(input("Ingrese Mes de nacimiento: "))
    anio_n = int(input("Ingrese Año de nacimiento: "))

    dia_hoy, mes_hoy, anio_hoy = 8, 7, 2026

    if not es_fecha_valida(dia_n, mes_n, anio_n):
        print("[ERROR] La fecha ingresada no es válida.")
    else:
        edad = anio_hoy - anio_n
        # Ajuste si todavía no cumplió años este año
        if mes_n > mes_hoy or (mes_n == mes_hoy and dia_n > dia_hoy):
            edad -= 1
        if edad < 0:
            edad = 0

        print(f"\n[SISTEMA] Fecha de hoy: {dia_hoy}/{mes_hoy}/{anio_hoy}")
        print(f"[SISTEMA] Fecha de nacimiento: {dia_n}/{mes_n}/{anio_n}")
        if es_bisiesto(anio_n):
            print("[INFO] Año de nacimiento bisiesto.")
        print(f"[SISTEMA] Edad calculada: {edad} años.")
        print("=" * 53)
except ValueError:
    print("[ERROR] Deben ingresar números enteros.")
