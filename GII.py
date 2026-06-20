import numpy as np


def compute_gii(P_raw, tol=1e-10):
    """
    Compute the scalar Genetic Inflammatory Index (GII)
    from a raw genetic Prakriti vector.

    Parameters
    ----------
    P_raw : tuple or list
        Raw Prakriti scores (V, P, K)

    tol : float
        Numerical tolerance for rounding near-zero values

    Returns
    -------
    theta : float
        Angular deviation from Sama Prakriti (degrees)

    gii : float
        Genetic Inflammatory Index

    P_hat : ndarray
        Normalized Prakriti vector
    """

    # Convert to numpy array
    P_raw = np.array(P_raw, dtype=float)

    # Normalize constitutional vector
    P_hat = P_raw / np.linalg.norm(P_raw)

    # Sama Prakriti reference vector
    S_hat = np.array([1, 1, 1]) / np.sqrt(3)

    # Angular deviation from Sama
    dot_product = np.dot(P_hat, S_hat)
    dot_product = np.clip(dot_product, -1.0, 1.0)

    theta = np.degrees(np.arccos(dot_product))

    # Projection onto Sama axis
    P_proj = dot_product * S_hat

    # Drift vector
    D = P_hat - P_proj

    # Components
    e_V, e_P, e_K = D

    # Scalar GII
    gii = e_V + e_P - e_K

    # Numerical cleanup
    if abs(gii) < tol:
        gii = 0.0

    return theta, gii, P_hat


# --------------------------------------------------
# Example constitutional archetypes
# --------------------------------------------------

cases = {
    'Sama':   (5, 5, 5),
    'Vata':   (9, 4, 2),
    'Pitta':  (5, 8, 2),
    'Kapha':  (4, 3, 8),
}


print("Case    | Raw (V,P,K) | Normalized (Vₛ,Pₛ,Kₛ) | θ (°) | GII")
print("-" * 78)

for name, raw in cases.items():

    theta, gii, P_hat = compute_gii(raw)

    print(
        f"{name:7} | {raw} | "
        f"({P_hat[0]:.3f}, {P_hat[1]:.3f}, {P_hat[2]:.3f}) | "
        f"{theta:5.1f} | {gii:6.3f}"
    )
