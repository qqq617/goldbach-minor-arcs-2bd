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

theorem atl_scales (x s : ℝ)
    (hx : 1866/4000 < x) (hx' : x ≤ 1/2)
    (hs : 2113/4000 ≤ s) (hs' : s ≤ 2115/4000) :
    28/1000 < s-x ∧ s-x ≤ 1/16-1/4000 ∧
      21/40 < s ∧ s < 529/1000 := by refine ⟨?_,?_,?_,?_⟩ <;> linarith

theorem atl_left (x e : ℝ) (hx : x ≤ 1866/4000) (he : e ≤ 1/16) :
    x+e ≤ 529/1000 := by linarith

theorem atl_strip {U S T b e : ℕ} (hb : 0 < b) (hst : S ≤ T)
    (hs : S / b ≤ U) (z : ℝ) :
    (if e ≤ U ∧ T < b*e then z else 0) +
      (if e ≤ U ∧ S < b*e ∧ b*e ≤ T then z else 0) =
      (if e ≤ U then z else 0)-(if e ≤ S/b then z else 0) := by
  have h : e ≤ S/b ↔ b*e ≤ S := by rw [Nat.le_div_iff_mul_le hb, Nat.mul_comm e b]
  by_cases h₁ : e ≤ S/b
  · have h₂ := h.mp h₁
    simp [h₁,le_trans h₁ hs,not_lt.mpr h₂,not_lt.mpr (le_trans h₂ hst)]
  · have h₂ := lt_of_not_ge (mt h.mpr h₁)
    by_cases h₃ : b*e ≤ T
    · simp [h₁,h₂,h₃,not_lt.mpr h₃]
    · simp [h₁,h₂,h₃,lt_of_not_ge h₃]

theorem atl_average {ι κ : Type*} (S : Finset ι) (D : Finset κ)
    (p : ι → ℝ) (v : κ → ℝ) (h : ι → κ → ℝ)
    (z : ℝ) (hp : ∑ i ∈ S, p i = 1) :
    (∑ i ∈ S, p i * (z-∑ j ∈ D, v j*h i j)) =
      z - ∑ j ∈ D, v j*(∑ i ∈ S, p i*h i j) := by
  simp only [mul_sub, sum_sub_distrib, ← sum_mul, hp, one_mul]
  congr 1
  simp only [mul_sum]
  rw [sum_comm]
  refine sum_congr rfl fun j _ => sum_congr rfl fun i _ => ?_
  ring

theorem atl_positive {ι : Type*} (S : Finset ι) (p v : ι → ℝ)
    (hp : ∑ i ∈ S, p i = 1) (hn : ∀ i ∈ S, 0 ≤ p i)
    (E : ℝ) (hv : ∀ i ∈ S, |v i| ≤ E) :
    |∑ i ∈ S, p i * v i| ≤ E := by
  refine (abs_sum_le_sum_abs _ _).trans ?_
  calc
    _ ≤ ∑ i ∈ S, p i * E := by
      refine sum_le_sum fun i hi => ?_
      rw [abs_mul,abs_of_nonneg (hn i hi)]
      exact mul_le_mul_of_nonneg_left (hv i hi) (hn i hi)
    _ = E := by rw [← sum_mul,hp,one_mul]

theorem atl_void (x y : ℝ) (hx : x ≤ 1/2) (hy : y ≤ 28/1000) :
    x+y < 2113/4000 := by linarith

theorem atl_errors (x a b y t : ℝ)
    (h : |x-a| ≤ t) (h' : |b-y| ≤ t) :
    |x+y-(a+b)| ≤ 2*t := by
  rw [abs_le] at h h' ⊢
  constructor <;> linarith
end GoldbachCollab.MajorBridge
end
