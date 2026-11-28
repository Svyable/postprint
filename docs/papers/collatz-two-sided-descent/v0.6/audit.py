"""Exact finite projections of Tao's Syracuse law; no trajectory sampling."""
import json
from fractions import Fraction


def audit(depth=6):
    masses, den, m = [1], 1, 1
    rows = []
    for k in range(1, depth+1):
        mod = 3*m
        period = 2*m
        d = (1 << period)-1
        nxt = [0]*mod
        # Fold the infinite geometric law into one complete period.
        inv = 1
        for j in range(1, period+1):
            inv = inv*((mod+1)//2) % mod
            coeff = 1 << (period-j)
            for y, mass in enumerate(masses):
                if mass:
                    nxt[(3*y+1)*inv % mod] += coeff*mass
        newden = den*d
        assert sum(nxt) == newden
        assert all(nxt[r] == 0 if r%3 == 0 else nxt[r] > 0 for r in range(mod))
        assert all(sum(nxt[r::m])*den == masses[r]*newden for r in range(m))
        mx = Fraction(max(nxt), newden)
        assert mx <= Fraction(2,3)*Fraction(40,63)**(k-1)
        energy = Fraction(2*mod//3*sum(a*a for a in nxt), newden**2)
        if rows:
            assert energy > previous_energy
        rows.append(dict(depth=k, units=2*mod//3, max_mass_approx=round(float(mx), 10), energy_approx=round(float(energy), 10)))
        previous_energy = energy
        masses, den, m = nxt, newden, mod
    return dict(depth=depth, exact_normalization_checks=depth, exact_projection_checks=sum(3**k for k in range(depth)), max_bound_checks=depth, strict_energy_checks=depth-1, rows=rows)


if __name__ == '__main__':
    print(json.dumps(audit(), indent=2))
