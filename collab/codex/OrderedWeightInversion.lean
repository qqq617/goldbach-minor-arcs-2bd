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


theorem ow_joint_cancel {ι : Type} (s : Finset ι) (h : s.Nonempty)
    (v : ι → ℝ) (hv : ∀ i ∈ s, 0 ≤ v i) (B : ℝ)
    (ht : ∑ i ∈ s, v i ≤ B) :
    ∑ t ∈ s.powerset,
      (if ∑ i ∈ t, v i ≤ B then ∏ _i ∈ t, (-1 : ℤ) else 0) = 0 := by
  calc
    _ = ∑ t ∈ s.powerset, ∏ _i ∈ t, (-1 : ℤ) := by
      apply sum_congr rfl
      intro t hmem
      have hle : ∑ i ∈ t, v i ≤ ∑ i ∈ s, v i :=
        sum_le_sum_of_subset_of_nonneg (mem_powerset.mp hmem)
          (fun i hi _ ↦ hv i hi)
      exact ite_eq_left (hle.trans ht)
    _ = ∏ _i ∈ s, ((1 : ℤ) + -1) := (prod_one_add (f := fun _ ↦ (-1 : ℤ)) s).symm
    _ = 0 := by
      obtain ⟨i, hi⟩ := h
      exact prod_eq_zero hi (by norm_num)

theorem ow_prefix (u p b : ℝ) (hu : u ≤ b) (hp : p ≤ b)
    (h : b < u+p) : b < u+p ∧ u+p ≤ 2*b := by
  exact ⟨h,by linarith⟩

theorem ow_one (x y z : ℝ) :
    (x+y+z)-2*y-2*z = x-y-z := by ring

theorem ow_two (x y z : ℝ) :
    (x+y+z)-2*(y+3*z)+6*z = x-y+z := by ring

theorem ow_coarsen_one (a b t : ℝ) (ha : 29965 ≤ a) (ha' : a ≤ 30280)
    (ht : 49995 ≤ t) (ht' : t ≤ 50000) (hab : a+b=t) :
    19715 ≤ b ∧ b ≤ 20035 := by
  constructor <;> linarith

theorem ow_coarsen_two (a b c : ℝ)
    (ha : 6710 ≤ a) (ha' : a ≤ 7730) (hb : 6710 ≤ b) (hb' : b ≤ 7730)
    (hc : c=a+b) (h : ¬ (13980 ≤ c ∧ c ≤ 17400)) :
    12960 ≤ c ∧ c < 13980 := by
  have h₁ : c ≤ 17400 := by linarith
  exact ⟨by linarith, lt_of_not_ge (fun hh ↦ h ⟨hh,h₁⟩)⟩

#print axioms ow_joint_cancel
#print axioms ow_prefix
#print axioms ow_one
#print axioms ow_two
#print axioms ow_coarsen_one
#print axioms ow_coarsen_two

end GoldbachCollab.MajorBridge
end
