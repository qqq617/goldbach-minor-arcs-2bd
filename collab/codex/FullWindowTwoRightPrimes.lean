import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace GoldbachCollab.FullWindowTwoRightPrimes

theorem fifthPair {x y z t u : ℚ}
    (h1 : 134/1000 < x) (h2 : x ≤ y) (h3 : y ≤ z) (h4 : z ≤ t) (h5 : t ≤ u)
    (hs : x+y+z+t+u ≤ 801/1000) :
    268/1000 < x+y ∧ x+y ≤ 3204/10000 ∧ y ≤ 16675/100000 := by
  constructor
  · linarith
  constructor <;> linarith

theorem mixedPair {a x : ℚ} (ha : 199/1000 ≤ a) (hb : a ≤ 201/1000)
    (hx : 134/1000 < x) (hy : x ≤ 183/1000) :
    333/1000 < a+x ∧ a+x ≤ 384/1000 := by constructor <;> linarith

theorem split {ν e t : ℚ} (he : 59/1000 ≤ e) (he' : e ≤ 61/1000)
    (ht : t ≤ 251/1000) (hn : 266/1000 ≤ ν) :
    (ν ≤ 317/1000 → 317/1000 ≤ ν+e ∧ ν+e ≤ 384/1000 ∧ t+5/1000 ≤ ν) ∧
    (317/1000 < ν → t+e+5/1000 ≤ ν) := by
  constructor
  · intro h
    constructor
    · linarith
    constructor <;> linarith
  · intro h
    linarith

theorem frequency {b p s : ℚ} (hb : 317/1000 ≤ b) (hb' : b ≤ 384/1000)
    (hp : 308/1000 ≤ p) (hp' : p ≤ 312/1000)
    (hs : 229/1000 ≤ s) (hs' : s ≤ 231/1000) :
    83/1000 ≤ b+p+2*s-1 ∧ b+p+2*s-1 ≤ 158/1000 ∧
    (7/32)*(2*b+3*s-1)-(b+p+2*s-1) ≤ -(367/32000) := by
  constructor
  · linarith
  constructor <;> linarith

theorem determinantNormalization (b p s : ℚ) :
    (b-p)+(b+p+2*s-1)-s = 2*b+s-1 ∧
    (b-p)+2*(b+p+2*s-1)+s-2*b = b+p+5*s-2 := by
  constructor <;> ring

theorem savings {b p s : ℚ} (hb : b ≤ 384/1000) (hp : p ≤ 312/1000)
    (hs : s ≤ 231/1000) :
    2*b+s-1 ≤ -(1/1000) ∧
    -2+7/64+1/4+b+p+4*s ≤ -(33/1600) := by constructor <;> linarith

theorem residualShape {x y z : ℚ} (hx : 183/1000 < x) (hz : 384/1000 < z)
    (hs : x+y+z ≤ 801/1000) (hb : 2*z < x+y+z) :
    y < 234/1000 ∧ z < 801/2000 := by constructor <;> linarith

end GoldbachCollab.FullWindowTwoRightPrimes

#print axioms GoldbachCollab.FullWindowTwoRightPrimes.fifthPair
#print axioms GoldbachCollab.FullWindowTwoRightPrimes.mixedPair
#print axioms GoldbachCollab.FullWindowTwoRightPrimes.split
#print axioms GoldbachCollab.FullWindowTwoRightPrimes.frequency
#print axioms GoldbachCollab.FullWindowTwoRightPrimes.determinantNormalization
#print axioms GoldbachCollab.FullWindowTwoRightPrimes.savings
#print axioms GoldbachCollab.FullWindowTwoRightPrimes.residualShape
