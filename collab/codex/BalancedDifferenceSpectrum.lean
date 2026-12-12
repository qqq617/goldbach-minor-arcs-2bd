import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace GoldbachCollab.BalancedDifferenceSpectrum

-- All variables are exponents to base A. B is log_A(K0/K), v is a divisor exponent.
theorem trueDualLength (s h v b : ℚ) :
    3*s-(h+s-b-v)=s+(s-h)+(v+b) := by ring

theorem retainedLengths {s h v b : ℚ} (hv : 0 ≤ v) (hb : 0 ≤ b)
    (hy : s ≤ h+s-b-v) :
    let m := 3*s-(h+s-b-v)
    s+(s-h) ≤ m ∧ m ≤ 2*s ∧ v+b ≤ h := by
  dsimp only
  repeat' first | constructor | linarith

theorem singletonCost (x q : ℚ) :
    (max 0 (x/2-q))/2=max 0 (x/4-q/2) := by
  rcases le_total (0:ℚ) (x/2-q) with h|h
  · rw [max_eq_right h,max_eq_right (show (0:ℚ) ≤ x/4-q/2 by linarith)]
    ring
  · rw [max_eq_left h,max_eq_left (show x/4-q/2 ≤ (0:ℚ) by linarith)]
    ring

theorem zeroMode {r b : ℚ} (hr : 0 ≤ r) :
    -2*(r+b)+(r+b) ≤ -b := by linarith

theorem shortDualBlock {s r b : ℚ} (hs : 0 ≤ s) (hr : s/3 ≤ r) (hb : 0 ≤ b) :
    let m := s+r+b
    (s-2*m)+s+r+(7/32)*m ≤ -b := by
  dsimp only
  linarith

theorem longDualBlock {s h t b : ℚ} (ht : t ≤ 0) :
    let m := s+(s-h)+b
    (s-2*m)+(t+m)+(s-h)-(7/32)*t ≤ -b ∧
    (s-2*m)+(t+m)+(s-h)+s/4+(t+m)-2*s-(7/32)*t ≤ s/4-h := by
  dsimp only
  constructor <;> linarith

theorem geometricMinimum {h b g : ℚ} :
    (7/32)*b + min g (h-b) ≤ (25/32)*g+(7/32)*h := by
  have h₁ := min_le_left g (h-b)
  have h₂ := min_le_right g (h-b)
  linarith

theorem smallScale {b h : ℚ} (hb : 0 ≤ b) (hh : (7/32)*b ≤ h) :
    (7/32)*b-h ≤ 0 ∧ (7/32)*b-b ≤ 0 := by
  constructor <;> linarith

theorem dyadicJ {j s : ℚ} (hj : j ≤ s) :
    j+(7/32)*(s-j) ≤ s := by linarith

theorem increasingG {g f s h : ℚ} (hg : g ≤ f) :
    g+(7/64)*(f-g) ≤ f ∧
    g+(7/64)*(f-g)+(s/4+(25/32)*(g-h))/2 ≤ f+(s/4+(25/32)*(f-h))/2 := by
  constructor <;> linarith

theorem shortAxis {y h s b : ℚ} (hy : y ≤ h+s-b) (hb : 0 ≤ b) :
    2*(y-s) ≤ 2*h-b := by linarith

end GoldbachCollab.BalancedDifferenceSpectrum

#print axioms GoldbachCollab.BalancedDifferenceSpectrum.trueDualLength
#print axioms GoldbachCollab.BalancedDifferenceSpectrum.retainedLengths
#print axioms GoldbachCollab.BalancedDifferenceSpectrum.singletonCost
#print axioms GoldbachCollab.BalancedDifferenceSpectrum.zeroMode
#print axioms GoldbachCollab.BalancedDifferenceSpectrum.shortDualBlock
#print axioms GoldbachCollab.BalancedDifferenceSpectrum.longDualBlock
#print axioms GoldbachCollab.BalancedDifferenceSpectrum.geometricMinimum
#print axioms GoldbachCollab.BalancedDifferenceSpectrum.smallScale
#print axioms GoldbachCollab.BalancedDifferenceSpectrum.dyadicJ
#print axioms GoldbachCollab.BalancedDifferenceSpectrum.increasingG
#print axioms GoldbachCollab.BalancedDifferenceSpectrum.shortAxis
