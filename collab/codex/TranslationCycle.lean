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

/- The orthogonal splitting and lifting equations of 433. -/

theorem tcy_pole (A m b y l j : ℤ) (hy : m*b+l*y=A) :
    m*(b+l*j)+l*(y-m*j)=A := by linear_combination hy

theorem tcy_lift (A m b y l j z a : ℤ) (hy : m*b+l*y=A) (hl : l ≠ 0) :
    l*a ∣ A-(m+l*z)*(b+l*j) ↔ a ∣ (y-m*j)-z*(b+l*j) := by
  have he : A-(m+l*z)*(b+l*j)=l*((y-m*j)-z*(b+l*j)) := by
    linear_combination -hy
  rw [he]
  exact mul_dvd_mul_iff_left hl

theorem tcy_injective (A m b y l j k z a : ℤ) (hy : m*b+l*y=A)
    (hj : a ∣ (y-m*j)-z*(b+l*j)) (hk : a ∣ (y-m*k)-z*(b+l*k)) :
    a ∣ A*(j-k) := by
  rcases hj with ⟨p,hp⟩
  rcases hk with ⟨q,hq⟩
  refine ⟨(b+l*j)*q-(b+l*k)*p, ?_⟩
  linear_combination (b+l*j)*hq - (b+l*k)*hp - (j-k)*hy

theorem tcy_shift {ι : Type*} (E : Finset ι) (t : ι → ℝ) (m u : ℝ)
    (ht : ∑ i ∈ E, (t i-m) = 0) :
    ∑ i ∈ E, (t i-u)^2 =
      (∑ i ∈ E, (t i-m)^2) + (E.card : ℝ)*(m-u)^2 := by
  calc
    _ = ∑ i ∈ E, ((t i-m)^2 + (2*(m-u))*(t i-m) + (m-u)^2) := by
      apply sum_congr rfl
      intro i _
      ring
    _ = _ := by
      rw [sum_add_distrib, sum_add_distrib, ← mul_sum, ht, mul_zero, add_zero]
      simp

theorem tcy_minimum {ι : Type*} (E : Finset ι) (t : ι → ℝ) (m u : ℝ)
    (ht : ∑ i ∈ E, (t i-m) = 0) :
    ∑ i ∈ E, (t i-m)^2 ≤ ∑ i ∈ E, (t i-u)^2 := by
  rw [tcy_shift E t m u ht]
  exact le_add_of_nonneg_right (by positivity)

theorem tcy_projection (a l g h u v m : ℝ)
    (ha : 0 < a) (hl : 0 < l) (hu : 0 < u) (hv : 0 < v) :
    a*(m/(l*a*u*v))=m/(l*u*v) ∧ g*(a*h)=(a*g)*h := by
  constructor
  · field_simp
  · ring

theorem tcy_err (F P : ℝ) (hp : 0 < P) (he : P^2 ≤ F) :
    (F+P^2)/P ≤ 2*F/P := by
  rw [div_le_div_iff_of_pos_right hp]
  linarith

theorem tcy_compare (X Y E : ℝ) (he : |X-Y| ≤ E) :
    X^2 ≤ 2*Y^2+2*E^2 ∧ Y^2 ≤ 2*X^2+2*E^2 := by
  have hs : (X-Y)^2 ≤ E^2 := by
    simpa only [sq_abs] using pow_le_pow_left₀ (abs_nonneg (X-Y)) he 2
  constructor
  · nlinarith [sq_nonneg (X-2*Y)]
  · nlinarith [sq_nonneg (Y-2*X)]

end GoldbachCollab.MajorBridge
end
