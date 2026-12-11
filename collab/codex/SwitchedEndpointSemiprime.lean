import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace GoldbachCollab.SwitchedEndpointSemiprime

/-- The strict lower endpoint comes from cancelling the complete sum on the small part. -/
theorem strictDivisorWindow {U u e j : ℕ} (hu : 0 < u) (hj : 0 < j) :
    (U / u < e ∧ e ≤ U / j) ↔ (U < e*u ∧ e*j ≤ U) := by
  rw [Nat.div_lt_iff_lt_mul hu, Nat.le_div_iff_mul_le hj]

/-- Cross-multiplication on the integer line preserves the original shift. -/
theorem lineIdentity (a c r v w h k : ℤ) :
    h*a*(v-c*r*k) + h*c*r*(w+a*k) = h*(a*v+c*r*w) := by ring

/-- No coprimality among the three factors of the common denominator is needed. -/
theorem differenceNumerator (v t d d' h h' i : ℤ) :
    (h*i*d'-h'*i*d)*(v*t) = (h*d'-h'*d)*i*(v*t) := by ring

theorem switchedPowers {r w : ℚ} (hr₁ : 7/16-1/1000 ≤ r)
    (hr₂ : r ≤ 7/16) (hw : w ≤ 1/2+21/1000+1/32) :
    r+w ≤ 98975/100000 ∧ 2*w-r/4 ≤ 995375/1000000 := by
  constructor <;> linarith

theorem compositeCeiling {p m : ℚ} (hm : 1/32 < m) (hw : p+m ≤ 481/1000) :
    p < 1799/4000 ∧ p < 9/20 := by
  constructor <;> linarith

theorem movingPowers {r w ε : ℚ} (hr₁ : 7/16-ε ≤ r) (hr₂ : r ≤ 7/16)
    (hw : w ≤ 1/2+7/128-ε) :
    r+w ≤ 127/128-ε ∧ 2*w-r/4 ≤ 1-7*ε/4 := by
  constructor <;> linarith

theorem movingCeiling {p m s ε : ℚ} (hm : 7/128-ε < m+s) (hb : p+m+s ≤ 1/2) :
    p < 57/128+ε := by linarith

def momentLower (t : ℚ) : ℚ :=
  ((1-t)^2/2 + (1-t)^3/3 + (1-t)^4/4 + (1-t)^5/5 + (1-t)^6/6)/t

/-- Rational lower bound for twice the first-moment exponent after the log estimate. -/
theorem momentMargins (s : ℚ) (hs : momentLower (347/500) ≤ s) :
    1/12 < s ∧ 1/200 < s-1/60-1/16 := by
  norm_num [momentLower] at hs
  constructor <;> linarith

#print axioms strictDivisorWindow
#print axioms lineIdentity
#print axioms differenceNumerator
#print axioms switchedPowers
#print axioms compositeCeiling
#print axioms movingPowers
#print axioms movingCeiling
#print axioms momentMargins

end GoldbachCollab.SwitchedEndpointSemiprime
