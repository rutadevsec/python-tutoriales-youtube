import string


def verificar_pass(password):
    # Lista para guardar los consejos de mejora
    errores = []

    # Regla 1: Longitud mínima de 12 caracteres
    if len(password) < 12:
        errores.append("- Debe tener al menos 12 caracteres.")

    # Regla 2: Al menos una letra mayúscula
    if not any(caracter.isupper() for caracter in password):
        errores.append("- Debe incluir al menos una letra MAYÚSCULA.")

    # Regla 3: Al menos una letra minúscula
    if not any(caracter.islower() for caracter in password):
        errores.append("- Debe incluir al menos una letra minúscula.")

    # Regla 4: Al menos un número
    if not any(caracter.isdigit() for caracter in password):
        errores.append("- Debe incluir al menos un número (0-9).")

    # Regla 5: Al menos un símbolo especial
    simbolos = string.punctuation
    if not any(caracter in simbolos for caracter in password):
        errores.append(
            "- Debe incluir al menos un símbolo especial (!, @, #, $, etc.)."
        )

    # Resultado final
    if len(errores) == 0:
        return True, "¡Excelente! Tu contraseña es muy segura."
    else:
        return False, errores


# --- Programa principal ---
print("=== VERIFICADOR DE SEGURIDAD DE CONTRASEÑAS ===")

while True:
    password_usuario = input(
        "\nIntroduce una contraseña para analizar (o escribe 'salir'): "
    )

    if password_usuario.lower() == "salir":
        print("Saliendo del programa. ¡Mantente seguro!")
        break

    es_segura, resultado = verificar_pass(password_usuario)

    if es_segura:
        print(f"\n[OK] {resultado}")
    else:
        print("\n[ALERTA] Contraseña débil. Debes corregir lo siguiente:")
        for error in resultado:
            print(error)