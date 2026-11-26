import numpy as np

def compute_tent_bifurcation(p_min=0.0, p_max=2.0, num_p=1500, n_transient=500, n_keep=200, x0=0.2):
    """Calcula los puntos del diagrama de bifurcación para el Mapa de Tienda."""
    p_vals = np.linspace(p_min, p_max, num_p)
    x = np.full_like(p_vals, x0)

    # Transitorio
    for i in range(n_transient):
        x = np.where(x < 0.5, p_vals * x, p_vals * (1.0 - x))
        mask = (x < 1e-14) & (p_vals > 1.0)
        if np.any(mask):
            x[mask] = x0 + ((i + 1) * 1e-4) % 0.1

    # Estados asintóticos
    x_kept = np.empty((n_keep, num_p))
    for i in range(n_keep):
        x = np.where(x < 0.5, p_vals * x, p_vals * (1.0 - x))
        mask = (x < 1e-14) & (p_vals > 1.0)
        if np.any(mask):
            x[mask] = x0 + ((i + 501) * 1e-4) % 0.1
        x_kept[i] = x

    p_flat = np.tile(p_vals, (n_keep, 1)).ravel()
    x_flat = x_kept.ravel()
    return p_vals, x_kept, p_flat, x_flat


def compute_logistic_bifurcation(r_min=1.0, r_max=4.0, num_r=1500, n_transient=500, n_keep=200, x0=0.5):
    """Calcula los puntos del diagrama de bifurcación para el Mapa Logístico."""
    r_vals = np.linspace(r_min, r_max, num_r)
    x = np.full_like(r_vals, x0)

    for _ in range(n_transient):
        x = r_vals * x * (1.0 - x)

    x_kept = np.empty((n_keep, num_r))
    for i in range(n_keep):
        x = r_vals * x * (1.0 - x)
        x_kept[i] = x

    r_flat = np.tile(r_vals, (n_keep, 1)).ravel()
    x_flat = x_kept.ravel()
    return r_vals, x_kept, r_flat, x_flat
