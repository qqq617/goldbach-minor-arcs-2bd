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

theorem sdp_factor (x y : ℝ) :
    (1-x)^2+y^2 = 1-2*x+(x^2+y^2) := by ring

theorem sdp_chord (x y : ℝ) (h : x^2+y^2 = 1) :
    (1-x)^2+y^2 ≤ 4 := by
  have hx : -1 ≤ x := by nlinarith [sq_nonneg (x+1),sq_nonneg y]
  linarith [sdp_factor x y]

theorem sdp_quotient (p a : ℝ) (hp : 3 ≤ p) (ha : 0 ≤ a) :
    a/(p-2) ≤ 3*(a/p) := by
  have hp' : 0 < p-2 := by linarith
  have h : 0 < p := by linarith
  field_simp
  nlinarith

theorem sdp_drop (n y : ℝ) (hn : 0 < n) (hy : 1/(10*n) ≤ y) :
    1 ≤ 10*n*y := by
  have hn' : 0 < 10*n := by linarith
  rw [div_le_iff₀ hn'] at hy
  linarith

theorem sdp_expand {ι : Type*} (S : Finset ι) (f g : ι → ℝ) :
    (∑ i ∈ S, f i)*(∑ j ∈ S, g j) =
       ∑ i ∈ S, ∑ j ∈ S, f i*g j := by rw [sum_mul]; simp only [mul_sum]

theorem sdp_tilt {ι : Type*} (S : Finset ι)
    (w f : ι → ℝ) (z : ℝ)
    (hf : ∀ i ∈ S, 0 ≤ f i) (hw : ∀ i ∈ S, z ≤ w i) :
    z*(∑ i ∈ S, f i) ≤ ∑ i ∈ S, w i*f i := by
  rw [mul_sum]
  exact sum_le_sum fun i hi => mul_le_mul_of_nonneg_right (hw i hi) (hf i hi)

theorem sdp_twodiff {ι : Type*} (S : Finset ι)
    (w : ι → ℝ) (f : ι → ℝ → ℝ) (x y : ℝ) :
    (∑ i ∈ S, w i*f i 0) - (∑ i ∈ S, w i*f i x) -
        ((∑ i ∈ S, w i*f i y) - (∑ i ∈ S, w i*f i (x+y))) =
    ∑ i ∈ S, w i*((f i 0-f i y)-(f i x-f i (x+y))) := by
  rw [← sum_sub_distrib, ← sum_sub_distrib, ← sum_sub_distrib]
  refine sum_congr rfl fun i _ => ?_
  ring

theorem sdp_product {ι : Type*} (S : Finset ι)
    (g a : ι → ℝ) (t : ℝ)
    (hg : ∀ i ∈ S, 0 ≤ g i) (ha : ∀ i ∈ S, g i ≤ t*a i) :
    (∏ i ∈ S, g i) ≤ t^S.card * ∏ i ∈ S, a i := by
  calc
    _ ≤ ∏ i ∈ S, t*a i := Finset.prod_le_prod₀ hg ha
    _ = _ := by rw [prod_mul_distrib,prod_const]
end GoldbachCollab.MajorBridge
end
