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


/-! Integer translates in the positive square of 411. -/

set_option maxHeartbeats 1500000

theorem shifthit_integral {ι : Type*} (T : Finset ι) (x : ι → ℝ)
    (a : ι → ℤ → ℝ) (J : Finset ℤ)
    (ha : ∀ i ∈ T, ∑ j ∈ J, a i j = 1) :
    (∑ i ∈ T, ∑ j ∈ J, x i*a i j) = ∑ i ∈ T, x i := by
  apply Finset.sum_congr rfl
  intro i hi
  rw [← Finset.mul_sum, ha i hi, mul_one]

theorem shifthit_unit (x y Δ : ℝ) (j k z : ℤ) (h : x-y = (z:ℝ)*Δ)
    (hd : 0 < Δ) :
    x+(j:ℝ)*Δ = y+(k:ℝ)*Δ ↔ k = j+z := by
  constructor
  · intro he
    have hm : (k:ℝ)*Δ = ((j:ℝ)+z)*Δ := by linear_combination h-he
    have hn := mul_right_cancel₀ hd.ne' hm
    exact_mod_cast hn
  · rintro rfl
    push_cast
    linear_combination h

theorem shifthit_cross (a b k z l m : ℤ) :
    k+(a+z*l) = b+z*m ↔ (k+a-b) = z*(m-l) := by
  constructor
  · intro h
    linear_combination h
  · intro h
    linear_combination h

theorem shifthit_zero (m n z r s t Y Y' : ℤ)
    (hr : s-t = r*m) (hz : z ∣ m)
    (hy : s*Y-t*Y'=z*n) : z ∣ s*(Y-Y') := by
  obtain ⟨a, ha⟩ := hz
  refine ⟨n-r*a*Y', ?_⟩
  linear_combination hy-Y'*hr-r*Y'*ha

theorem shifthit_bound (a b : ℤ → ℝ) (J : Finset ℤ)
    (k : ℤ) (W : ℝ) (h : ∀ i ∈ J, 0 ≤ a i)
    (g : ∀ i ∈ J, b (i+k) ≤ W) (ht : ∑ i ∈ J, a i = 1) :
    (∑ i ∈ J, a i*b (i+k)) ≤ W := by
  calc
    _ ≤ ∑ i ∈ J, a i * W :=
      Finset.sum_le_sum fun i hi => mul_le_mul_of_nonneg_left (g i hi) (h i hi)
    _ = W := by rw [← Finset.sum_mul, ht, one_mul]

theorem shifthit_cost (H S E : ℝ) (hh : H ≠ 0) (he : E ≠ 0) :
    (H*H)*(S/H)*((1:ℝ)/E) = S*H/E := by
  field_simp

theorem shifthit_l2 {ι : Type*} (J : Finset ι) (a b : ι → ℝ) :
    (∑ i ∈ J, (a i-b i)^2) =
      (∑ i ∈ J, a i^2) - (∑ i ∈ J, b i^2)
        - 2*((∑ i ∈ J, a i*b i) - ∑ i ∈ J, b i^2) := by
  simp only [sub_sq, Finset.sum_add_distrib, Finset.sum_sub_distrib,
    ← Finset.mul_sum, mul_assoc]
  ring

theorem shifthit_scales (f g h x p : ℝ) (hg : g ≤ f)
    (hm : f+h-x ≤ -0.02493) (hp : p ≤ 0.023) :
    p+(g+0.0006)-(x-h) ≤ -0.00133 ∧
    g+0.0001-(g+0.0006) = -0.0005 := by
  constructor <;> linarith

end GoldbachCollab.MajorBridge
end
