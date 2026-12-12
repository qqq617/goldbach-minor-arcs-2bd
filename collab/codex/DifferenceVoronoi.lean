import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace GoldbachCollab.DifferenceVoronoi

-- Here u is the signed product of the Fourier mode and the divisor v.
theorem inverseWithoutSecondPrime {x p s d b u z : ℤ}
    (hd : x*d*p-b*s=1) (hx : x*p=u+s*z) :
    u*d=1+s*(b-z*d) := by
  linear_combination hd - d*hx

-- The two integral Atkin-Lehner matrices have quotient in Gamma_0(s*p).
theorem sameCusp {x y p s d e b c : ℤ}
    (h : x*d*p-b*s=1) (h' : y*e*p-c*s=1) :
    (x*p*e-b*s)*(-s*c+d*y*p) - (-x*c+b*y)*(s*p*(e-d)) = 1 := by
  calc
    _ = (x*d*p-b*s)*(y*e*p-c*s) := by ring
    _ = 1 := by rw [h, h']; norm_num

-- Real and imaginary parts of the vertical-line identity, multiplied by s.
-- The argument on the right has real part -d/s and imaginary part t.
theorem verticalLine {x p s d b t y : ℚ}
    (hd : x*d*p-b*s=1) (ht : s*(s*p*t)*y=1) :
    -x*p*d+b*s = -(s*(s*p*t)*y) ∧ (s*p*t)*x = x*p*(s*t) := by
  constructor
  · linarith
  · ring

theorem progression {h j s p v n i z : ℤ}
    (hd : h*p-j*s=v*n) (hi : p*i=1+s*z) :
    h = v*n*i+s*(j*i-h*z) := by
  linear_combination i*hd - h*hi

-- Equation (13), with i,j the two inverses modulo s.
theorem inversePair {s v r t i j l a b c : ℤ}
    (hi : v*r*i=1+s*b) (hj : v*t*j=1+s*c) (hl : l=i-j+s*a) :
    l*v*r*t-(t-r)=s*(t*b-r*c+a*v*r*t) := by
  linear_combination t*hi - r*hj + v*r*t*hl

-- An integral reciprocal difference away from zero has a small denominator.
theorem exactPairSmall {r t l : ℤ} (h : l*r*t=t-r) (hl : l ≠ 0) :
    -2 ≤ r ∧ r ≤ 2 ∨ -2 ≤ t ∧ t ≤ 2 := by
  by_contra! hn
  have hr : r ≤ -3 ∨ 3 ≤ r := by omega
  have ht : t ≤ -3 ∨ 3 ≤ t := by omega
  have hsign : l ≤ -1 ∨ 1 ≤ l := by omega
  have hp : l*(r*t)=t-r := by rw [← mul_assoc, h]
  rcases hr with hr | hr <;> rcases ht with ht | ht
  · have hrt : 0 ≤ r*t := by nlinarith
    rcases hsign with hneg | hpos
    · nlinarith [mul_le_mul_of_nonneg_right hneg hrt]
    · nlinarith [mul_le_mul_of_nonneg_right hpos hrt]
  · have hrt : r*t ≤ 0 := by nlinarith
    rcases hsign with hneg | hpos
    · nlinarith [mul_le_mul_of_nonpos_right hneg hrt]
    · nlinarith [mul_le_mul_of_nonpos_right hpos hrt]
  · have hrt : r*t ≤ 0 := by nlinarith
    rcases hsign with hneg | hpos
    · nlinarith [mul_le_mul_of_nonpos_right hneg hrt]
    · nlinarith [mul_le_mul_of_nonpos_right hpos hrt]
  · have hrt : 0 ≤ r*t := by nlinarith
    rcases hsign with hneg | hpos
    · nlinarith [mul_le_mul_of_nonneg_right hneg hrt]
    · nlinarith [mul_le_mul_of_nonneg_right hpos hrt]

-- All remaining variables are logarithms to base A.
theorem smallOrDual {k v s h : ℚ} (hk : k ≤ h+s) (hv : 0 ≤ v) :
    k-v ≤ s ∨ (2*s-h ≤ 3*s-(k-v) ∧ 3*s-(k-v) ≤ 2*s) := by
  by_cases ht : k-v ≤ s
  · exact Or.inl ht
  · exact Or.inr ⟨by linarith, by linarith⟩

theorem coefficientScale (h s k v : ℚ) :
    (h-s)+(k-v-3*s/2) = h+s/2-(3*s-(k-v)) ∧
    (2*s-h)-(3*s-(k-v))=k-(s+h)-v := by
  constructor <;> ring

theorem dualNorm {h s k v t : ℚ}
    (hs : 0 ≤ s) (hk : k ≤ h+s) (hv : 0 ≤ v) (ht : t ≤ 3*s-(k-v)) :
    (h-s)+(k-v-3*s/2)+(t+(s-h))/2 ≤ h+(k-(s+h))/2 ∧
    (h-s)+(k-v-3*s/2)+(s-h) ≤ h+(k-(s+h))/2 := by
  constructor <;> linarith

theorem exceptionalWeight {u s j t : ℚ} (hu : u ≤ s) (hj : j ≤ s) :
    u-t ≤ 2*s-(j+t) := by linarith

theorem badShortIndices {b s : ℚ} (hb : 0 ≤ b) :
    7/64*b-s/2 ≤ max 0 (b/4-s) := by
  have hg := le_max_left (0:ℚ) (b/4-s)
  have hd := le_max_right (0:ℚ) (b/4-s)
  linarith

theorem axisScale {k s h v : ℚ} (hk : k ≤ h+s) (hv : 0 ≤ v) :
    (k-v-s)/2+(k-v-s)/2 ≤ h+(k-(h+s))/2 := by linarith

end GoldbachCollab.DifferenceVoronoi

#print axioms GoldbachCollab.DifferenceVoronoi.inverseWithoutSecondPrime
#print axioms GoldbachCollab.DifferenceVoronoi.sameCusp
#print axioms GoldbachCollab.DifferenceVoronoi.verticalLine
#print axioms GoldbachCollab.DifferenceVoronoi.progression
#print axioms GoldbachCollab.DifferenceVoronoi.inversePair
#print axioms GoldbachCollab.DifferenceVoronoi.exactPairSmall
#print axioms GoldbachCollab.DifferenceVoronoi.smallOrDual
#print axioms GoldbachCollab.DifferenceVoronoi.coefficientScale
#print axioms GoldbachCollab.DifferenceVoronoi.dualNorm
#print axioms GoldbachCollab.DifferenceVoronoi.exceptionalWeight
#print axioms GoldbachCollab.DifferenceVoronoi.badShortIndices
#print axioms GoldbachCollab.DifferenceVoronoi.axisScale
