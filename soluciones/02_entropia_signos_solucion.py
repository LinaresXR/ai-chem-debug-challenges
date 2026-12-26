 # Solución Reto 02: Variación de entropía en argón (proceso isocórico)
import math

R_J_MOL_K = 8.314  # J / (mol * K)


def calcular_delta_s_isocorico(
    n_moles: float,
    t1_k: float,
    t2_k: float,
    r_constante: float = R_J_MOL_K,
) -> float:
    """Calcula Delta S (J/K) para un gas monoatómico ideal a volumen constante."""
    if n_moles <= 0:
        raise ValueError("El número de moles debe ser mayor que 0.")
    if t1_k <= 0 or t2_k <= 0:
        raise ValueError("Las temperaturas absolutas deben ser mayores que 0 K.")

    cv_m = 1.5 * r_constante
    return n_moles * cv_m * math.log(t2_k / t1_k)


if __name__ == "__main__":
    n = 3.0
    T1 = 500.0  # K
    T2 = 300.0  # K

    ds_correcto = calcular_delta_s_isocorico(n, T1, T2)
    print(f"Delta S correcto: {ds_correcto:.2f} J/K")

