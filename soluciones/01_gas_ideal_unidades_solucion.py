# Solución Reto 01: Cálculo correcto de volumen de un gas ideal
# Enunciado: Calcular el volumen en litros de 2 moles de gas ideal
# a 25 °C y 1.5 atm. (R = 0.08206 L·atm / (mol·K))

KELVIN_OFFSET = 273.15


def celsius_a_kelvin(temperatura_c: float) -> float:
    """Convierte temperatura de grados Celsius a Kelvin."""
    temperatura_k = temperatura_c + KELVIN_OFFSET
    if temperatura_k <= 0:
        raise ValueError("La temperatura absoluta debe ser mayor que 0 K.")
    return temperatura_k


def calcular_volumen_gas_ideal(
    n_moles: float,
    temperatura_c: float,
    presion_atm: float,
    r_constante: float = 0.08206,
) -> float:
    """Calcula V = (n * R * T) / P con T en Kelvin y P en atm."""
    if presion_atm <= 0:
        raise ValueError("La presión debe ser mayor que 0 atm.")

    temperatura_k = celsius_a_kelvin(temperatura_c)
    volumen_l = (n_moles * r_constante * temperatura_k) / presion_atm
    return volumen_l


if __name__ == "__main__":
    n = 2.0
    T_c = 25.0  # °C
    P_atm = 1.5  # atm

    volumen_correcto = calcular_volumen_gas_ideal(n, T_c, P_atm)
    print(f"Temperatura absoluta: {celsius_a_kelvin(T_c):.2f} K")
    print(f"El volumen correcto es: {volumen_correcto:.2f} L")