# Reto 01: Cálculo de volumen de un gas ideal (Generado con IA)
# Problema: Calcular el volumen en litros de 2 moles de gas ideal
# a 25 °C y 1.5 atm. (R = 0.08206 L·atm / mol·K)

def calcular_volumen_gas_ideal(n_moles, temperatura_c, presion_atm):
    R = 0.08206  # L*atm / (mol*K)
    # Error sutil 1: ¿Está en la unidad correcta de temperatura?
    # Error sutil 2: Revisa el despeje de PV = nRT
    volumen = (n_moles * R * temperatura_c) * presion_atm
    return volumen

n = 2.0
T = 25.0  # °C
P = 1.5   # atm

V = calcular_volumen_gas_ideal(n, T, P)
print(f"El volumen calculado es: {V:.2f} L")

