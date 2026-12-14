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

theorem ofp_euler {ι R : Type*} [CommRing R] (s : Finset ι) (f : ι → R) :
    ∏ i ∈ s, (1-f i) =
      ∑ t ∈ s.powerset, (-1:R)^t.card * ∏ i ∈ t, f i := by
  have hh := Finset.prod_one_add (f:=fun i => (-1:R)*f i) s
  simp_rw [Finset.prod_mul_distrib,Finset.prod_const] at hh
  simpa only [neg_one_mul,sub_eq_add_neg] using hh

theorem ofp_constant {ι R : Type*} [CommRing R] (s : Finset ι)
    (hs : s.Nonempty) :
    ∑ t ∈ s.powerset, (-1:R)^t.card = 0 := by
  simpa [zero_pow (Finset.card_ne_zero.mpr hs)] using
    (ofp_euler s (fun _ => (1:R))).symm

theorem ofp_even {R : Type*} [CommRing R] (k : ℕ) :
    1-(-1:R)^(2*k)=0 := by rw [pow_mul]; simp

theorem ofp_odd {R : Type*} [CommRing R] (k : ℕ) :
    1-(-1:R)^(2*k+1)=2 := by
  rw [pow_succ, pow_mul]
  norm_num

theorem ofp_overlap {ι : Type*} (s : Finset ι) (a b : ι → ℝ)
    (h : (∑ i ∈ s, b i ^ 2) = ∑ i ∈ s, a i ^ 2) :
    ∑ i ∈ s, a i*b i ≤ ∑ i ∈ s, a i ^ 2 := by
  have hh : (∑ i ∈ s, 2*(a i*b i)) ≤ ∑ i ∈ s, (a i^2+b i^2) :=
    Finset.sum_le_sum (fun i _ => by nlinarith [sq_nonneg (a i-b i)])
  rw [←Finset.mul_sum,Finset.sum_add_distrib,h] at hh
  linarith

theorem ofp_diagonal_count (m : ℝ) :
    m^2+2*((m-1)*m*(2*m-1)/6)=(2*m^3+m)/3 := by ring

theorem ofp_far_tail (σ : ℝ) (hs : 0 < σ) :
    3-3*(1+σ) < -σ/2 ∧ σ/4+1-(1+σ) < -σ/2 := by
  constructor <;> linarith

theorem ofp_cutoff (u w d : ℝ) (hu : 60 ≤ u) (hu' : u ≤ 65)
    (hw : -25 ≤ w) (hw' : w ≤ 25) (hd : 0 ≤ d) (hd' : d ≤ 570) :
    0 < u-w ∧ u-w < 100 ∧ -1000 < u-d-w ∧ u-d-w < 1000 := by
  constructor
  · linarith
  refine ⟨by linarith, by linarith, by linarith⟩

theorem ofp_gap (x σ : ℝ) (hx : x ≤ 3) (hs : 0 < σ) :
    x-3*(1+σ) < -σ := by linarith

end GoldbachCollab.MajorBridge
end
