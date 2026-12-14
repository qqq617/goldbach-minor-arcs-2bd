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

theorem rfo_weight_card {ι : Type*} (S : Finset ι) (w : ι → ℝ) (a : ℝ) :
    (∏ p ∈ S, a*w p) = a^S.card * ∏ p ∈ S, w p := by
  rw [Finset.prod_mul_distrib, Finset.prod_const]

theorem rfo_weight_mask {ι : Type*} (S : Finset ι) (w : ι → ℝ)
    (P : ι → Prop) [DecidablePred P] :
    ∏ p ∈ S, (if P p then 0 else w p) =
      if ∃ p ∈ S, P p then 0 else ∏ p ∈ S, w p := by
  split
  · rename_i h
    obtain ⟨p,hp,hp'⟩ := h
    exact Finset.prod_eq_zero hp (ite_eq_left hp')
  · rename_i h
    refine Finset.prod_congr rfl ?_
    intro p hp
    exact ite_eq_right (fun hp' => h ⟨p,hp,hp'⟩)

theorem rfo_first_occurrence {ι : Type*} (S : Finset ι) (hS : S.Nonempty)
    (z : ℝ) (hz : 0 ≤ z) : z ≤ ∑ _p ∈ S, z := by
  obtain ⟨p,hp⟩ := hS
  exact Finset.single_le_sum (f:=fun _ => z) (fun _ _ => hz) hp

theorem rfo_band (a e θ γ : ℝ) (ha : 0 ≤ a) (ha' : a ≤ 2)
    (he : 0 < e) (ht : 1/2-e ≤ θ) (ht' : θ ≤ 1/2)
    (hg : 1/2-e ≤ γ) :
    a*(1-θ)+2*(θ-γ) ≤ a/2+4*e := by
  nlinarith [mul_le_mul_of_nonneg_left ht ha, mul_le_mul_of_nonneg_right ha' he.le]

theorem rfo_pressure (u d : ℝ) (hu : u ≤ 3) (hd : 0 < d) : u * (4*(d/1000)) ≤ d/50 := by
  nlinarith

theorem rfo_small (m d : ℝ) (hd : 0 < d) :
    m+d/20 + (1-d-m)-1 < -(4/5)*d := by linarith

theorem rfo_omega (m d : ℝ) (hd : 0 < d) :
    m+d/20-(m+d) < -(4/5)*d := by linarith

theorem rfo_repeat (m d : ℝ) (hd : 0 < d) (hd' : d < 1/10)
    (hm : m ≤ 4/5) :
    m+d/20-(1-d/8)*(m+d) < -(4/5)*d := by
  nlinarith [mul_le_mul_of_nonneg_left hm hd.le]

theorem rfo_multiplier (T j x h : ℝ) (hj : j ≤ T) (hx : x ≤ 1/100)
    (hT : T ≤ 1/100) (hh : h ≤ j+x) : 2*h ≤ 1/10 := by linarith

theorem rfo_low_window (b a d : ℝ) (hb : b ≤ 19/100) (hb' : 0 ≤ b)
    (ha : a ≤ 13/10) (hd : d ≤ 1/20) : 1-d-(1+a)*b > 1/2 := by
  nlinarith [mul_le_mul_of_nonneg_right ha hb']

end GoldbachCollab.MajorBridge
end
