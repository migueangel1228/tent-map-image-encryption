"""
Módulo de inicialización: Modelos dinámicos, cálculo del Coeficiente de Lyapunov, diagramas de bifurcación y cifrado caótico 1D.
"""

from .maps import LogisticMap, TentMap
from .lyapunov import (
    calculate_lyapunov_exponent,
    analytical_lyapunov_tent,
    analytical_lyapunov_logistic_fixed_point,
    lyapunov_logistic_spectrum,
    lyapunov_tent_spectrum,
)
from .bifurcation import (
    compute_tent_bifurcation,
    compute_logistic_bifurcation,
)
from .cipher import (
    generate_keystream,
    encrypt_image,
    decrypt_image,
    calculate_metrics,
)
from .visualizer import (
    plot_logistic_lyapunov,
    plot_tent_lyapunov,
    plot_comparison,
    plot_encryption_demo,
    plot_tent_bifurcation,
    plot_logistic_bifurcation,
    plot_bifurcation_comparison,
)

__all__ = [
    "LogisticMap",
    "TentMap",
    "calculate_lyapunov_exponent",
    "analytical_lyapunov_tent",
    "analytical_lyapunov_logistic_fixed_point",
    "lyapunov_logistic_spectrum",
    "lyapunov_tent_spectrum",
    "compute_tent_bifurcation",
    "compute_logistic_bifurcation",
    "generate_keystream",
    "encrypt_image",
    "decrypt_image",
    "calculate_metrics",
    "plot_logistic_lyapunov",
    "plot_tent_lyapunov",
    "plot_comparison",
    "plot_encryption_demo",
    "plot_tent_bifurcation",
    "plot_logistic_bifurcation",
    "plot_bifurcation_comparison",
]
