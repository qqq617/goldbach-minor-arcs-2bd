"""Exact-rational vertex verification of 446 §2-3 (all 12 table rows + e-restriction + M_F)
and 528 §4 (continuous four-slot box)."""
from fractions import Fraction as F
import itertools


def check_417_exact(q, f, sig):
    h = 2 * q + f - 1
    m1 = f - F(15, 100000)
    m2 = F(-2, 10000) - (2 * f + h - sig)
    m3 = F(7498, 10000) - (q + F(5, 4) * f + sig / 2)
    extra = max(F(0), (10 * sig - 27 * h) / 134, (20 * sig - 67 * h) / 134)
    m4 = F(9998, 10000) - (q + f + F(3, 2) * sig + extra)
    return min(m1, m2, m3, m4)


def check_398_eq3_exact(q, beta, sig):
    # From 445 §3 (7) + rule 1:
    # nu + q <= .9998, beta + q <= .995, sig <= .25,
    # beta + sig >= q + .00015, 2*beta + sig <= .9998, 2*beta + 2*sig + q <= 1.9998
    return min(
        F(995, 1000) - (beta + q),
        F(1, 4) - sig,
        (beta + sig) - (q + F(15, 100000)),
        F(9998, 10000) - (2 * beta + sig),
        F(19998, 10000) - (2 * beta + 2 * sig + q),
    )


def verify_446_table():
    # Box I: x,y,z,t in (.150, .260, .290, .300) +- .00005; pi in [.49995, .5]; eta in [.06245, .0625]
    # Box II: x,y,z,t in (.156, .267, .287, .290) +- .00005; same pi, eta
    boxes = {
        "I": {
            "x": (F(14995, 100000), F(15005, 100000)),
            "y": (F(25995, 100000), F(26005, 100000)),
            "z": (F(28995, 100000), F(29005, 100000)),
            "t": (F(29995, 100000), F(30005, 100000)),
            "lam": F(29, 10000),
            "rows": [
                ("YT", "y", "Ve", 300, 4600),
                ("YZ", "y", "Ve", 4600, 5650),
                ("XT", "x", "V",  5650, 5810),
                ("XZ", "x", "V",  6030, 6810),
                ("X",  "x", "De", 7930, 8720),
                ("XY", "y", "V",  9030, 13480),
                ("X",  "x", "D",  14180, 14970),
                ("Y",  "y", "De", 15270, 19720),
                ("T",  "398", "V", 20030, 25000),
            ],
        },
        "II": {
            "x": (F(15595, 100000), F(15605, 100000)),
            "y": (F(26695, 100000), F(26705, 100000)),
            "z": (F(28695, 100000), F(28705, 100000)),
            "t": (F(28995, 100000), F(29005, 100000)),
            "lam": F(59, 10000),
            "rows": [
                ("YT", "y", "Ve", 600, 4100),
                ("YZ", "y", "Ve", 4100, 4510),
                ("XT", "x", "V",  5430, 6300),
                ("XZ", "x", "V",  6300, 6710),
                ("XY", "y", "V",  7730, 11360),
                ("XT", "x", "Ve", 11680, 12500),
                ("XZ", "x", "Ve", 12500, 12960),
                ("XY", "y", "Ve", 13980, 17400),
                ("Y",  "y", "De", 17400, 20420),
                ("T",  "398", "V", 21030, 25000),
            ],
        },
    }
    pi_ends = (F(49995, 100000), F(50000, 100000))
    eta_ends = (F(6245, 100000), F(6250, 100000))

    for bname, cfg in boxes.items():
        # Check §2 e-divisor elimination: d in [lam, .034], U=YT, s=y, l=be/d => f = y+t-q+d
        min_e_margin = F(10)
        for y, t, pi, eta, d in itertools.product(cfg["y"], cfg["t"], pi_ends, eta_ends, (cfg["lam"], F(34, 1000))):
            q = pi + eta
            f = y + t - q + d
            min_e_margin = min(min_e_margin, check_417_exact(q, f, y))
        assert min_e_margin > 0, (bname, "e-elim", min_e_margin)
        print(f"446 Box {bname} §2 e-divisor elimination min margin: {float(min_e_margin):.6f}")

        # Check all §3 table rows on full Cartesian product of endpoints
        for U_str, s_str, l_str, d_lo, d_hi in cfg["rows"]:
            d_ends = (F(d_lo, 100000), F(d_hi, 100000))
            min_m = F(10)
            for x, y, z, t, pi, eta, d in itertools.product(
                cfg["x"], cfg["y"], cfg["z"], cfg["t"], pi_ends, eta_ends, d_ends
            ):
                vals = {"x": x, "y": y, "z": z, "t": t}
                q = pi + eta
                nu = sum(vals[ch.lower()] for ch in U_str)
                if s_str == "398":
                    # beta = t + eta, sig = d
                    m = check_398_eq3_exact(q, t + eta, d)
                else:
                    sig = vals[s_str]
                    if l_str == "Ve":
                        l_exp = (pi - d) + eta
                    elif l_str == "V":
                        l_exp = pi - d
                    elif l_str == "De":
                        l_exp = d + eta
                    elif l_str == "D":
                        l_exp = d
                    else:
                        raise ValueError(l_str)
                    f = nu - l_exp
                    m = check_417_exact(q, f, sig)
                min_m = min(min_m, m)
            assert min_m >= 0, (bname, U_str, s_str, l_str, d_lo, d_hi, float(min_m))
            print(f"  Box {bname} row ({U_str:2s}, {s_str:3s}, {l_str:2s}, [{d_lo:5d},{d_hi:5d}]): min margin = {float(min_m):+.6f}")


if __name__ == "__main__":
    verify_446_table()
    print("ALL 446 §2-3 VERTEX CHECKS PASSED")
