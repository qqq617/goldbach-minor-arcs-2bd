import Mathlib.Analysis.Complex.Norm
import Mathlib.Analysis.MeanInequalities
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Ring

open Finset
namespace GoldbachCollab.HybridFirstFourier
variable {G : Type*} [AddCommGroup G] [Fintype G]

noncomputable def effectiveWeight (q : G → ℝ) (w : G → ℂ) (s : G) : ℝ :=
  ∑ b, q b * ‖w (s - b)‖

theorem window_cauchy (q : G → ℝ) (hq : ∀ b, 0 ≤ q b) (w F : G → ℂ) :
    (∑ b, q b * ‖∑ k, w k * F (b+k)‖^2) ≤
      (∑ k, ‖w k‖) * ∑ s, effectiveWeight q w s * ‖F s‖^2 := by
  classical
  have hlocal (b : G) : ‖∑ k, w k * F (b+k)‖^2 ≤
      (∑ k, ‖w k‖) * ∑ k, ‖w k‖ * ‖F (b+k)‖^2 := by
    have h := norm_sum_le univ (fun k => w k * F (b+k))
    simp only [Complex.norm_mul] at h
    apply (pow_le_pow_left₀ (norm_nonneg _) h 2).trans
    refine sum_sq_le_sum_mul_sum_of_sq_le_mul univ
      (fun k _ => norm_nonneg (w k))
      (fun k _ => mul_nonneg (norm_nonneg (w k)) (sq_nonneg _))
      (r := fun k => ‖w k‖ * ‖F (b+k)‖) (fun k _ => ?_)
    ring_nf
    exact le_rfl
  have hreindex (b : G) :
      (∑ k, ‖w k‖ * ‖F (b+k)‖^2) = ∑ s, ‖w (s-b)‖ * ‖F s‖^2 := by
    refine Fintype.sum_equiv (Equiv.addLeft b) _ _ ?_
    intro k
    change ‖w k‖ * ‖F (b+k)‖^2 = ‖w (b+k-b)‖ * ‖F (b+k)‖^2
    simp [add_comm b k]
  calc
    _ ≤ ∑ b, q b * ((∑ k, ‖w k‖) * ∑ k, ‖w k‖ * ‖F (b+k)‖^2) :=
      sum_le_sum fun b _ => mul_le_mul_of_nonneg_left (hlocal b) (hq b)
    _ = (∑ k, ‖w k‖) * ∑ s, effectiveWeight q w s * ‖F s‖^2 := by
      simp_rw [hreindex]
      let W : ℝ := ∑ k, ‖w k‖
      change (∑ b, q b * (W * ∑ s, ‖w (s-b)‖ * ‖F s‖^2)) =
        W * ∑ s, effectiveWeight q w s * ‖F s‖^2
      calc
        _ = ∑ b, W * (q b * ∑ s, ‖w (s-b)‖ * ‖F s‖^2) := by
          apply sum_congr rfl
          intro b _
          ring
        _ = _ := by
          rw [← mul_sum]
          congr 1
          simp only [effectiveWeight, mul_sum, sum_mul]
          rw [sum_comm]
          apply sum_congr rfl
          intro s _
          apply sum_congr rfl
          intro b _
          ring

theorem effectiveWeight_nonneg (q : G → ℝ) (hq : ∀ b, 0 ≤ q b) (w : G → ℂ) (s : G) :
    0 ≤ effectiveWeight q w s :=
  sum_nonneg fun b _ => mul_nonneg (hq b) (norm_nonneg (w (s-b)))

theorem effectiveWeight_zero_of_separated (q : G → ℝ) (w : G → ℂ)
    (h : ∀ b, q b ≠ 0 → w (-b) = 0) : effectiveWeight q w 0 = 0 := by
  apply sum_eq_zero
  intro b _
  by_cases hq : q b = 0
  · simp [hq]
  · simp [h b hq]

end GoldbachCollab.HybridFirstFourier
#print axioms GoldbachCollab.HybridFirstFourier.window_cauchy
#print axioms GoldbachCollab.HybridFirstFourier.effectiveWeight_zero_of_separated
