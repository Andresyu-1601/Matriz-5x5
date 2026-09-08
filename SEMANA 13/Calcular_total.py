def calcularSalarioSemanal(horas_trabajadas, tarifa_hora):
    """Calcula el salario semanal multiplicando las horas trabajadas por la tarifa por hora."""
    salario = horas_trabajadas * tarifa_hora
    return salario
if __name__ == "__main__":
    horas = 50.0
    tarifa = 12.50
    resultado = calcularSalarioSemanal(horas, tarifa)
    print(f"El salario semanal es: ${resultado:.2f}")