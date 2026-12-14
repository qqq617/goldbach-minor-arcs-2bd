import Mathlib.Analysis.Real.Sqrt
import Mathlib.Data.Int.ModEq
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

noncomputable section
open Finset
namespace GoldbachCollab.MajorBridge


theorem pcf_expansion (a b c d e f : ℝ) :
    (1-a)*(1-b)*(1-c)*(1-d)*(1-e)*(1-f) =
    ((1-a)*(1-b)*(1-c))*((1-d)*(1-e)*(1-f)) := by ring

theorem pcf_edge (n m d k : ℕ) (h : d ∣ Nat.gcd n m) (hr : k ∣ d) :
    k ∣ n ∧ k ∣ m :=
  ⟨dvd_trans hr (dvd_trans h (Nat.gcd_dvd_left _ _)),
   dvd_trans hr (dvd_trans h (Nat.gcd_dvd_right _ _))⟩

theorem pcf_vertex (x y z n : ℕ) :
    Nat.lcm (Nat.lcm x y) z ∣ n ↔ x ∣ n ∧ y ∣ n ∧ z ∣ n := by
  simp [Nat.lcm_dvd_iff, and_assoc]

theorem pcf_CS (a b : ℝ) : 2*a*b≤a^2+b^2 := by nlinarith [sq_nonneg (a-b)]

theorem pcf_collision (x b k : ℝ) (hk : 0≤k) :
    k*b^2*(x+b)^2 ≤ x^4/2+(2*k+2*k^2)*b^4 := by
  have hp : 0≤k*b^2 := by positivity
  nlinarith [sq_nonneg (x^2-2*k*b^2),mul_nonneg hp (sq_nonneg (x-b))]

theorem pcf_lower (x e z : ℝ) (h : |e-x| ≤ x/2+z) :
    x ≤ 2*e+2*z := by linarith [neg_le_abs (e-x)]

theorem pcf_upper (x e z : ℝ) (h : |e-x| ≤ x/2+z) (hx : 0≤x) :
    |e| ≤ 2*x+z := by
  rw [abs_le] at h ⊢
  constructor <;> linarith

theorem pcf_restrict (x y z w : ℕ) (hy : y ∣ z) (hz : z ∣ w) (hx : x ∣ w) :
    Nat.lcm x y ∣ w := Nat.lcm_dvd hx (dvd_trans hy hz)

end GoldbachCollab.MajorBridge
end
