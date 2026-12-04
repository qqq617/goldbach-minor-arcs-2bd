"""Reproduce the scalar exponent scan in Claude 014, using exact fractions."""

from fractions import Fraction as F


def spectral_margin(kappa, length, nu, alpha, theta):
    """Exponent of the target squared minus the exponent of the bound."""
    h = kappa + 2 * length - 1 + nu
    if h < 0:
        # With fixed exponent slack, smooth Poisson has no retained nonzero mode.
        return None
    k = nu - kappa
    frequency = h + k
    coefficient_norm_squared = nu + k + h
    band = max(frequency, 2 * nu)
    width = length + nu

    regular = (
        alpha * theta + length + nu + band + width,
        alpha * (1 + theta) + frequency + 2 * nu,
    )
    other = (
        length + nu + 2 * theta * (2 * length + nu / 2)
        + (1 - theta) * band + (1 - 2 * theta) * width,
        2 * length + frequency + nu,
    )
    target_squared = 4 * length + 4 * nu - 2 * kappa
    return target_squared - max(*regular, *other) - coefficient_norm_squared


def full_fold_ceiling(kappa, alpha, theta):
    """Upper endpoint with length=(1-kappa)/2 and nu>kappa."""
    return min(
        (1 - 2 * kappa - alpha * theta) / 3,
        (2 - 2 * kappa - alpha * (1 + theta)) / 3,
        ((1 - theta) * (1 - kappa) - kappa) / (3 * (1 - theta)),
        (1 - kappa) / 2,
    )


def main():
    kappas = (F(0), F(1, 50), F(1, 25), F(1, 16))
    cases = (("7/32, large residue", F(1), F(7, 32)),
             ("7/32, negligible residue exponent", F(0), F(7, 32)),
             ("0, large residue", F(1), F(0)))
    print("kappa:", *map(str, kappas))
    for label, alpha, theta in cases:
        grid = []
        exact = []
        for kappa in kappas:
            length = (1 - kappa) / 2
            bound = full_fold_ceiling(kappa, alpha, theta)
            admissible = []
            for i in range(1, 1000):
                nu = F(i, 1000)
                if nu <= kappa:
                    continue
                passes = spectral_margin(kappa, length, nu, alpha, theta) > 0
                assert passes == (nu < bound)
                if passes:
                    admissible.append(nu)
            grid.append(f"{float(max(admissible)):.3f}")
            exact.append(str(bound))
        print(label, "grid", *grid, "exact ceilings", *exact)


if __name__ == "__main__":
    main()
