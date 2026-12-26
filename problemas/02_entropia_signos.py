# Reto 02: Variación de entropía en argón (Generado con IA)
# Enunciado: Calcular la variación de entropía (Delta S, en J/K) de 3.0 mol
# de argón (gas monoatómico ideal, Cv_m = (3/2) R) que se enfría a volumen
# constante desde 500 K hasta 300 K.
#
# Pista: Revisa el signo físico del calor transferido y la fórmula
# Delta S = n * Cv_m * ln(T2 / T1).

import math

R_J_MOL_K = 8.314  # J / (mol * K)


def calcular_delta_s_isocorico(n_moles: float, t1_k: float, t2_k: float) -> float:
    cv_m = 1.5 * R_J_MOL_K
    # Error sutil 1: ¿El argumento del logaritmo va en orden T2/T1 o T1/T2?
    # Error sutil 2: ¿El signo de Delta S es coherente con un enfriamiento?
    delta_s = n_moles * cv_m * math.log(t2_k / t1_k)
    return delta_s


if __name__ == "__main__":
    n = 3.0
    T1 = 500.0  # K
    T2 = 300.0  # K

    ds = calcular_delta_s_isocorico(n, T1, T2)
    print(f"Delta S calculado (IA): {ds:.2f} J/K")

