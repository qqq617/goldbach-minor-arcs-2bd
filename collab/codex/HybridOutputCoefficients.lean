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


theorem hoc_inverse_small (A d x i j k : ℤ) (h : x*i = 1+d*j)
    (hk : k=A*i-1) :
    x*k-(A-x)=A*d*j := by
  rw [hk]
  linear_combination A*h

theorem hoc_divide_residue (A d Q g x s y j : ℤ)
    (hg : g ≠ 0) (hq : A*d = g*Q) (hk : x*(g*s) - g*y=A*d*j) :
    x*s ≡ y [ZMOD Q] := by
  rw [Int.modEq_iff_dvd]
  refine ⟨-j, ?_⟩
  apply mul_left_cancel₀ hg
  linear_combination -hk - j*hq

theorem hoc_class_weight (a t X y e : ℝ)
    (ha : a ≠ 0) (ht : t ≠ 0) :
    (X+e)/t-y/a = e/t+(1/t-1/a)*X+(X-y)/a := by
  field_simp
  ring

theorem hoc_principal_difference (a t p : ℝ)
    (ha : 0 < a) (ht : 0 < t) (h : a-t ≤ p*t) :
    1/t-1/a ≤ p/a := by
  field_simp
  linarith

theorem hoc_contract {I J : Type*} (s : Finset I) (t : Finset J)
    (x y : I → J → ℝ) (M N : ℝ) (hm : 0 ≤ M)
    (hx : ∀ i ∈ s, ∑ j ∈ t, (x i j)^2 ≤ M)
    (hy : ∑ i ∈ s, ∑ j ∈ t, (y i j)^2 ≤ N) :
    ∑ i ∈ s, (∑ j ∈ t, x i j*y i j)^2 ≤ M*N := by
  calc
    _ ≤ ∑ i ∈ s, M * (∑ j ∈ t, (y i j)^2) := by
        refine sum_le_sum ?_
        intro i hi
        exact (sum_mul_sq_le_sq_mul_sq t (x i) (y i)).trans
          (mul_le_mul_of_nonneg_right (hx i hi) (by positivity))
    _ ≤ M*N := by
        rw [←Finset.mul_sum]
        exact mul_le_mul_of_nonneg_left hy hm

theorem hoc_row_weight {I : Type*} (s : Finset I) (x w : I → ℝ)
    (c : ℝ) (hw : ∀ i ∈ s, |w i| ≤ c) :
    ∑ i ∈ s, (w i*x i)^2 ≤ c^2*(∑ i ∈ s, (x i)^2) := by
  rw [Finset.mul_sum]
  refine sum_le_sum ?_
  intro i hi
  rw [mul_pow]
  apply mul_le_mul_of_nonneg_right _ (sq_nonneg _)
  have h := abs_le.mp (hw i hi)
  nlinarith [h.1,h.2]

theorem hoc_two_heights (x y : ℝ)
    (hx : 12 ≤ x) (hx' : x ≤ 27) (hy : 99 ≤ x+y) :
    10 ≤ x ∧ 50+20 ≤ y := by constructor <;> linarith

theorem hoc_phase_split (A M N a Y D x y : ℝ)
    (ha : a ≠ 0) (hM : M ≠ 0) (hN : N ≠ 0)
    (hA : A ≠ 0) (hY : Y ≠ 0) (hd : D=A/Y) :
    (A-x*y)/(a*D)=Y/a*(1-M*N/A*(x/M)*(y/N)) := by
  rw [hd]
  field_simp

end GoldbachCollab.MajorBridge
end
