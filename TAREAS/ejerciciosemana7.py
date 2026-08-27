def main():
    sistema_activo = True
    tiene_permiso = False
    if sistema_activo:
        if tiene_permiso:
            print("Accion ejecutada con exito, El sistema está activo y tienes los permisos necesarios.")
        else:
            print("Accion denegada, El sistema está activo, pero no tienes permiso.")
    else:
        print("El sistema se encuentra inactivo, El sistema se encuentra inactivo.")
main()