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


theorem rp_inner (x y u : ℝ) :
    2 * |(x-u) * (x-y)| ≤ 4*x^2 + 2*u^2 + 2*y^2 := by
  rw [show 2 * |(x-u)*(x-y)| = |2*((x-u)*(x-y))| by rw [abs_mul (2:ℝ) ((x-u)*(x-y)), abs_of_pos (by norm_num : (0:ℝ) < 2)]]
  apply abs_le.mpr
  constructor
  · nlinarith [sq_nonneg (x+u), sq_nonneg (x+y), sq_nonneg (2*x-u-y)]
  · nlinarith [sq_nonneg (x+u), sq_nonneg (x+y), sq_nonneg (u-y)]

theorem rp_drop {ι : Type*} (I : Finset ι) (ν b : ι → ℝ) (M : ℝ)
    (hproj : ∑ i ∈ I, (b i)^2 ≤ ∑ i ∈ I, (ν i)^2)
    (hn : ∀ i ∈ I, 0 ≤ ν i) (hm : ∀ i ∈ I, ν i ≤ M) :
    ∑ i ∈ I, (b i)^2 ≤ M*(∑ i ∈ I, ν i) := by
  rw [mul_sum]
  refine hproj.trans (sum_le_sum fun i hi => ?_)
  rw [pow_two]
  exact mul_le_mul_of_nonneg_right (hm i hi) (hn i hi)

theorem rp_scale (B P N M D L : ℝ) (hB : B ≠ 0)
    (hN : N ≠ 0) (hM : M ≠ 0) (hD : D ≠ 0) (hp : P ≠ 0) :
    P*(P*M)/(P*B*D) * ((P*B*D)*N*L*(1+N/(P*B*D))) /
      (M*N^2/B) = L*(P^2/(N/B)+P/D) := by
  field_simp

theorem rp_saving (a f l d : ℝ) (hP : 0 < a) (hf : 2*a < f)
    (hl : 3*a < l) (hd : 0 ≤ d) :
    2*a-f-l < 0 ∧ a-d-l < 0 ∧ a+2*a-l < 0 := by
  refine ⟨?_, ?_, ?_⟩ <;> linarith

theorem rp_cross (c d u v : ℕ) :
    (c*v).Coprime (d*u) ↔
      c.Coprime d ∧ c.Coprime u ∧ v.Coprime d ∧ v.Coprime u := by
  simp only [Nat.coprime_mul_iff_left, Nat.coprime_mul_iff_right, and_assoc]
  exact ⟨fun ⟨a,b,e,f⟩ => ⟨a,e,b,f⟩, fun ⟨a,b,e,f⟩ => ⟨a,e,b,f⟩⟩
end GoldbachCollab.MajorBridge
end
