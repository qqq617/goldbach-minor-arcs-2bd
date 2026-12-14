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


theorem lli_ranges (θ δ : ℝ) (ht : θ < 1/2)
    (hd : 10*δ=1-2*θ) :
    0 < δ ∧ θ+δ < θ+2*δ ∧ θ+2*δ < θ+3*δ ∧
    (θ+2*δ)+(θ+δ) < 1 ∧ (θ+3*δ)+θ < 1 := by
  constructor
  · linarith
  refine ⟨by linarith,by linarith,by linarith,by linarith⟩

theorem lli_line_hit (p w v : ℝ) (hp : 0 < p)
    (hw : 0 ≤ w) (hv : 0 < v) :
    w/(v*(p+1)) ≤ w/(v*p) := by
  apply div_le_div_of_nonneg_left hw (by positivity)
  nlinarith

theorem lli_fresh_or_old {I : Type*} [DecidableEq I] (s old : Finset I)
    (f : I → ℝ) (v : ℝ) (hv : 0 < v)
    (h : ∑ i ∈ s, f i ≤ 1)
    (hf : ∀ i ∈ s, 0 ≤ f i) :
    ∑ i ∈ s, (if i ∈ old then 1/v else f i) ≤
       (old.card : ℝ)/v+1 := by
  calc
    _ ≤ ∑ i ∈ s, ((if i ∈ old then 1/v else 0) + f i) := by
      refine Finset.sum_le_sum ?_
      intro i hi
      split <;> linarith [hf i hi]
    _ = ∑ _i ∈ s.filter (fun i => i ∈ old), (1:ℝ)/v + ∑ i ∈ s, f i := by
      rw [Finset.sum_add_distrib, Finset.sum_filter]
    _ ≤ _ := by
      apply add_le_add _ h
      rw [sum_const,nsmul_eq_mul,←mul_div_assoc,mul_one]
      apply div_le_div_of_nonneg_right _ hv.le
      exact_mod_cast card_le_card (show s.filter (fun i => i ∈ old) ⊆ old from
        fun i hi => (Finset.mem_filter.mp hi).2)

theorem lli_relative_rank (n k c r g : ℝ)
    (hc : 2*r*(c+g) ≤ n*k) :
    -g*(n-2*r)+2*r*c ≤ -n*(g-k) := by linarith

theorem lli_padding_gain (k δ G : ℝ) (h : 2*G+6 < k*δ) :
    (2-δ*k)/2 < -G-2 := by linarith

theorem lli_empty_intervals (a b m f W : ℝ)
    (h : W=b-a-m*f) (he : 0 < f) (hm : 0 ≤ m) :
    W ≤ b-a ∧ b-a-W=m*f := by
  exact ⟨by nlinarith,by linarith⟩

theorem lli_complement_width (ε w k M : ℝ)
    (hε : 0 < ε) (hw : 0 ≤ w) (hk : 0 ≤ k) (hm : M*w=1/2-ε/2)
    (hs : k*w < ε/4) :
    (M-k)*w > 1/2-ε ∧ (M-k)*w ≤ 1/2 := by
  exact ⟨by linarith,by nlinarith⟩

end GoldbachCollab.MajorBridge
end
