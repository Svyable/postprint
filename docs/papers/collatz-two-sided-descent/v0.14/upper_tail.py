"""Extend the finite upper witness to the full valuation tail."""
import json
from pathlib import Path
from fractions import Fraction


def audit(path):
    row=json.loads(Path(path).read_text())
    assert row['exponent_interval']==['7/8','219/250']
    assert Fraction(row['certified_deficit'])==Fraction(1,2000)
    # For p >= 3/4, j=36+k, (3/2^j)^p <= 3*2^-27*(2/3)^k.
    assert 2**3 * 2**4 > 3**4  # 2^(3/4)>3/2
    tail=Fraction(6,2**27)*row['max_weight']
    assert tail < Fraction(row['min_weight'],4000)
    return dict(tail_upper=str(tail),per_row_reserve=str(Fraction(row['min_weight'],4000)),certified_full_deficit='1/4000',exponent_interval=row['exponent_interval'])

if __name__=='__main__':
    print(json.dumps(audit(Path(__file__).with_name('upper-results.json')),indent=2))
