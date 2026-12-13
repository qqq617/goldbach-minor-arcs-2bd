import Mathlib.Analysis.Real.Sqrt
import Mathlib.Data.Int.ModEq
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

noncomputable section
open Finset
namespace GoldbachCollab.MajorBridge


/-! The short block before the first square, 413. -/

theorem productblock_budget (N P M B G : ℝ) (h : P = B*G)
    (hp : P ≠ 0) :
    (N/P)*B*M*(M*N*G) = (M*N)^2 := by
  field_simp
  rw [h]
  ring

theorem productblock_norm (A X R D T B : ℝ)
    (h : X*(B*R) = A) (ht : T*D = B) :
    X*(D*R)*T = A := by
  rw [← h, ← ht]
  ring

theorem productblock_range (N B S D F T : ℝ)
    (hn : N = D*S) (hf : F*B = N) (ht : T*D = B) (hd : D ≠ 0) :
    F*T = S := by
  apply mul_right_cancel₀ hd
  rw [mul_assoc, ht, hf, hn, mul_comm]

theorem productblock_common (a b l r p : ℕ)
    (he : a = b+l*r) (ha : p ∣ a) (hb : p ∣ b)
    (hc : Nat.Coprime p l) : p ∣ r := by
  have ht : p ∣ b+l*r := he ▸ ha
  exact hc.dvd_of_dvd_mul_left ((Nat.dvd_add_right hb).mp ht)

theorem productblock_equal (a b l p : ℕ) (hab : b ≤ a)
    (he : l*p ∣ a-b) (hle : a-b < l*p) : a = b := by
  have hz : a-b = 0 := by
    by_contra hh
    exact (not_le.mpr hle) (Nat.le_of_dvd (Nat.pos_of_ne_zero hh) he)
  exact le_antisymm (Nat.sub_eq_zero_iff_le.mp hz) hab

theorem productblock_short (l r P B G : ℝ)
    (hl : B ≤ l) (hr : 0 ≤ r) (hs : l*r ≤ P)
    (hp : P = B*G) (hb : 0 < B) : r ≤ G := by
  apply le_of_mul_le_mul_left _ hb
  exact (mul_le_mul_of_nonneg_right hl hr).trans (hs.trans_eq hp)

theorem productblock_inner (s t d l m r c B : ℝ)
    (hd : 0 ≤ d) (hr : 0 ≤ r) (hs : c-d*s = l*r)
    (ht : c-d*t = m*r) (hl : |m-l| ≤ B) : d*|s-t| ≤ r*B := by
  have h : d*(s-t) = r*(m-l) := by linear_combination ht-hs
  rw [← abs_of_nonneg hd, ← abs_mul, h, abs_mul, abs_of_nonneg hr]
  exact mul_le_mul_of_nonneg_left hl hr

theorem productblock_induced (P a Q : ℝ) (ha : a ≠ 0) (hq : Q ≠ 0) :
    (P/a+Q^2)*(P/a)/(a*Q) = P^2/(a^3*Q)+P*Q/a^2 := by
  field_simp

theorem productblock_exponents (x y z p e g f h : ℝ)
    (hx : 0.22999 ≤ x) (hxy : x ≤ y) (hyz : y ≤ z) (hz : z ≤ 0.23001)
    (hp : 0.49999 ≤ p) (hp' : p ≤ 0.5)
    (he : 0.06249 ≤ e) (he' : e ≤ 0.0625)
    (hg : 0 ≤ g) (hg' : g ≤ 0.006)
    (hf : f = 1-y-z-p-g) (hh : h = 2*(p+e)+f-1) :
    0.03397 ≤ f ∧ 0.2699 < p+g-x ∧
    f+1.5*(p+e+f)-1 < -0.056 ∧ f-y-z < -0.41 ∧
    -0.0371 < f+h-x ∧ f+h-x ≤ -0.02493 ∧
    0.05648 < e-g ∧ 2*f+h-x < 0.0151 := by
  repeat' apply And.intro
  all_goals linarith

end GoldbachCollab.MajorBridge
end
