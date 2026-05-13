clave_correcta = "Python2026"
intento = input("Introduce la Palabra Clave secreta: ")
while intento != clave_correcta:
    print("Palabra incorrecta. Inténtalo de nuevo.")
    intento = input("Introduce la Palabra Clave secreta: ")
    print("Identidad verificada. Iniciando sesión...")