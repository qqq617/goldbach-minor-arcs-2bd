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


theorem tss_probability (p u : ℝ) (hp : 2 < p) (hu : 0 ≤ u) :
    0 ≤ u/(p-2+u) ∧ u/(p-2+u) < 1 ∧
      (1+(u-2)/p)*(u/(p-2+u)) = u/p := by
  have hg : 0 < p-2+u := by linarith
  have hp' : 0 < p := by linarith
  refine ⟨div_nonneg hu hg.le, (div_lt_one hg).mpr (by linarith), ?_⟩
  field_simp
  ring

theorem tss_diff (p u : ℝ) (hp : 2 < p) (hu : 0 ≤ u) :
    u/(p-2+u)-u/p = u*(2-u)/(p*(p-2+u)) := by
  have hs : 0 < p-2+u := by linarith
  have ht : 0 < p := by linarith
  field_simp
  ring

theorem tss_overlap {a b : ℝ} (ha : a = 0 ∨ a = 1)
    (hb : b = 0 ∨ b = 1) (h : a*b = 0) (u : ℝ) :
    (1+(u-1)*a)*(1-b) = 1+(u-1)*a-b := by
  rcases ha with ha|ha <;> rcases hb with hb|hb <;> simp [ha,hb] at h ⊢

theorem tss_expand {ι κ : Type*} (S : Finset ι) (B : Finset κ)
    (p : ι → ℝ) (f : κ → ℝ) (h : ι → κ → ℝ) :
    (∑ i ∈ S, p i * (∑ j ∈ B, f j * h i j)^2) =
      ∑ j ∈ B, ∑ k ∈ B, f j*f k*(∑ i ∈ S, p i * (h i j*h i k)) := by
  simp only [pow_two, sum_mul, mul_sum]
  rw [sum_comm]
  refine sum_congr rfl fun j _ => ?_
  rw [sum_comm]
  refine sum_congr rfl fun k _ => sum_congr rfl fun i _ => ?_
  ring

theorem tss_trunc {ι : Type*} (S : Finset ι) (f g : ι → ℝ)
    (R : ℝ) (hr : 0 < R) (hf : ∀ i ∈ S, R * |f i| ≤ g i) :
    |∑ i ∈ S, f i| ≤ (∑ i ∈ S, g i)/R := by
  refine (abs_sum_le_sum_abs _ _).trans ((le_div_iff₀ hr).mpr ?_)
  rw [sum_mul]
  exact sum_le_sum fun i hi => (mul_comm _ _).trans_le (hf i hi)

theorem tss_round (b r e a : ℝ) (hb : b ≤ 1/2) (hr : r ≤ 1/4)
    (he : e ≤ 1/16) (ha : a ≤ 1/100) :
    b+r+2*e+a ≤ 885/1000 ∧ r+e+a < 1 := by constructor <;> linarith

theorem tss_forced (p u : ℝ) (hp : 2 < p) (hu : 0 ≤ u)
    (x y : ℝ) :
    ((p-2)*x+u*y)/p =
     (1+(u-2)/p)*((1-u/(p-2+u))*x + u/(p-2+u)*y) := by
  have hs : 0 < p-2+u := by linarith
  have ht : 0 < p := by linarith
  field_simp
  ring

theorem tss_sieve (p u : ℝ) (hp : 0 < p) :
    1+(u-2)/p = 1+u/p-2/p := by
  field_simp
  ring
end GoldbachCollab.MajorBridge
end
