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

/-! Finite inequalities for notes 330 and 331. -/

theorem matrix_layer_volume {α : Type*} (s : Finset α) (x y : α → ℝ)
    {M H : ℝ} (h : (∑ i ∈ s, x i ^ 2) ≤ M)
    (g : (∑ i ∈ s, y i ^ 2) ≤ M * H ^ 2) :
    (∑ i ∈ s, x i * y i) ^ 2 ≤ (M * H) ^ 2 := by
  have hm : 0 ≤ M := le_trans (by positivity) h
  calc
    _ ≤ (∑ i ∈ s, x i ^ 2) * (∑ i ∈ s, y i ^ 2) :=
        Finset.sum_mul_sq_le_sq_mul_sq s x y
    _ ≤ M * (M * H ^ 2) := mul_le_mul h g (by positivity) hm
    _ = _ := by ring

theorem matrix_rank_cost {α : Type*} (s : Finset α) (y : α → ℝ) :
    (∑ i ∈ s, y i) ^ 2 ≤ (s.card : ℝ) * ∑ i ∈ s, y i ^ 2 := by
  simpa using Finset.sum_mul_sq_le_sq_mul_sq s (fun _ => (1 : ℝ)) y

theorem matrix_sieve_separated {α β : Type*} (s : Finset α) (t : Finset β)
    (cores active : α → ℝ) (sv : β → ℝ) {P Q H M E : ℝ}
    (he : 0 ≤ E)
    (he' : E ≤ P * ∑ i ∈ s, cores i + Q * ∑ i ∈ s, active i * cores i)
    (hcs : (∑ i ∈ s, cores i) ^ 2 ≤ (M * ∑ i ∈ t, sv i) ^ 2)
    (hact : (∑ i ∈ s, active i ^ 2) ≤ M)
    (hco : (∑ i ∈ s, cores i ^ 2) ≤ M * H ^ 2)
    (hsv : (∑ i ∈ t, sv i ^ 2) = H ^ 2) :
    E ^ 2 ≤ 2 * M ^ 2 * (P ^ 2 * t.card + Q ^ 2) * H ^ 2 := by
  have hr := matrix_rank_cost t sv
  rw [hsv] at hr
  have hm := matrix_layer_volume s active cores hact hco
  have h1 := mul_le_mul_of_nonneg_left hr (sq_nonneg M)
  rw [mul_pow] at hcs
  have h2 := mul_le_mul_of_nonneg_left (hcs.trans h1) (sq_nonneg P)
  have h3 := mul_le_mul_of_nonneg_left hm (sq_nonneg Q)
  have he2 := pow_le_pow_left₀ he he' 2
  have hi := sq_nonneg (P * ∑ i ∈ s, cores i - Q * ∑ i ∈ s, active i * cores i)
  linear_combination he2 + hi + 2*h2 + 2*h3

theorem matrix_additive_denominator {a x x' W b d : ℤ}
    (h : x*d*W-b*a=1) :
    x*(x'*d*W-a*b) ≡ x' [ZMOD a] := by
  rw [Int.modEq_iff_dvd]
  exact ⟨b*(x-x'), by linear_combination -x'*h⟩

theorem matrix_scaled_dual_pair {s a k C V Ω D D' X Y κ : ℝ}
    (hd : D'*κ=D) (hxy : X*Y*k*Ω=s*C*D*V^2)
    (b₁ b₂ U : ℝ) :
    (a*C*V^2*b₁*U)*(s*κ*C*V^2*b₂*U)*D' =
      X*Y*k*Ω*C*V^2*a*(b₁*b₂)*U^2 := by
  rw [hxy, ← hd]
  ring

theorem matrix_threshold {σ α u : ℝ} (h : 4*u=σ-3*α) :
    σ-α/2-3*u=σ/4+7*α/4 ∧ 5*α/2+u=σ/4+7*α/4 := by
  constructor <;> linarith

end GoldbachCollab.MajorBridge
end
