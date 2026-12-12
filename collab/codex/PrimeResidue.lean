import MatrixSieve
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

/-! Local operator and scale calculations for notes 332–333. -/

theorem residue_conjugate_lower {P b c u r : ℤ}
    (h : r*u - b*c = 1) (v : ℤ) :
    (c + u*P*v)*u - u*c = P*(u^2*v) ∧
    -(c+u*P*v)*b+u*r=1-P*v*u*b ∧
    (r+b*P*v)*u-b*c=1+P*v*b*u := by
  refine ⟨by ring, ?_, ?_⟩ <;> linear_combination h

theorem residue_gauss_product {α K : Type*} [DecidableEq α] [Field K]
    (s : Finset α) (x y : α → K) (a : K) (h : ∑ i ∈ s, y i = 0)
    (g : ∀ i ∈ s, x i * y i = 1) :
    (∑ i ∈ s, ∑ j ∈ s, ((if j = i then a else 0) * (x i * y j) - x i * y j))
        = (s.card : K) * a := by
  calc
    _ = ∑ _i ∈ s, a := by
      apply Finset.sum_congr rfl
      intro i hi
      rw [Finset.sum_sub_distrib, ← Finset.mul_sum, h, mul_zero, sub_zero]
      simp [ite_mul, hi, g i hi]
    _ = _ := by simp

theorem residue_low_cost {h j B α : ℝ}
    (ha : 0 ≤ α)
    (cases : (h=j ∧ B=2*α ∧ 0 ≤ j) ∨ (h=α ∧ j=0 ∧ B=3*α) ∨
      (h=j+α ∧ α ≤ j ∧ B=4*α)) :
    α+B-h+j ≤ 4*α ∧ α+B-h ≤ 3*α := by
  rcases cases with ⟨a,b,c⟩|⟨a,b,c⟩|⟨a,b,c⟩ <;> constructor <;> linarith

theorem residue_low_final {α X Y R S : ℝ}
    (hx : X ≤ α+S) (hy : Y ≤ α+2*S) (hr : R ≤ 0.6*S) :
    4*α+(X+Y-2*S)-0.4*S ≤ 6*α+0.6*S ∧
    5*α+X+R-S ≤ 6*α+0.6*S := by
  constructor <;> linarith

theorem prime_residue_choice {n s q : ℝ}
    (hn : 0.5705 ≤ n) (hs : 2*s ≤ n) (hql : 0.545 ≤ q) (hqu : q ≤ 0.5625)
    (hgain : 2*n+3*s-2 ≤ 0.0103 + (7/16)*(q-0.5625)) :
    ∃ a : ℝ, 0.0002 ≤ a ∧ a ≤ 0.0104+(7/16)*(q-0.5625) ∧
      a+0.001 ≤ n-q ∧ n+(3/2)*s-1-a/2 ≤ -0.00005 := by
  refine ⟨max 0.0002 (2*n+3*s-2+0.0001), le_max_left _ _, ?_, ?_, ?_⟩
  · exact max_le (by linarith) (by linarith)
  · rcases le_total (0.0002:ℝ) (2*n+3*s-2+0.0001) with h|h
    · rw [max_eq_right h]
      linarith
    · rw [max_eq_left h]
      linarith
  · linarith [le_max_right (0.0002:ℝ) (2*n+3*s-2+0.0001)]

theorem prime_residue_inputs {n s q a h f r : ℝ}
    (hn : 0.5705 ≤ n) (hn' : n ≤ 0.5776)
    (hs : 0.281 ≤ s) (hs' : 2*s ≤ n) (hq : 0.545 ≤ q) (hq' : q ≤ 0.5625)
    (ha : a ≤ 0.0104+(7/16)*(q-0.5625))
    (hh : h=n+q-1) (hf : f=n-q) (hr : r=s-h) :
    0.4*s ≤ r ∧ r ≤ 0.6*s ∧ a ≤ 0.06*s ∧ 7*a-0.4*s ≤ -0.039 ∧
    a+(7/32)*(h+s)-h ≤ -0.016 ∧
    3*a+(7/32)*s-(25/32)*r ≤ -0.017 ∧
    (1+f)/2-2*s+a ≤ -0.035 ∧ a-(25/32)*h ≤ -0.079 := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> linarith

theorem prime_residue_interpolate {D V g C h a W : ℝ}
    (hv : W ≤ V) (hg : W ≤ g) :
    (7/32)*D+(7/64)*(a+h-2*D-2*V)+(57/64)*(C+W) ≤
       (7/64)*(a+h)+(57/64)*C+(43/64)*g := by
  linarith

theorem prime_residue_error {n s q a : ℝ}
    (hn : n ≤ 0.5776) (hs : 2*s ≤ n) (hq : 0.545 ≤ q)
    (ha : a ≤ 0.0104+(7/16)*(q-0.5625)) :
    (7/64)*(a+(n+q-1))+(57/64)*((17/4+7/64)*a+s/4-(n+q-1))+
      (43/64)*(n-q-a) ≤ -0.00046 := by
  linarith

theorem prime_residue_equal {n s q a : ℝ}
    (hn : n ≤ 0.5776) (hs : 0.281 ≤ s) (hq : 0.545 ≤ q) (hq' : q ≤ 0.5625)
    (ha : 0 ≤ a) :
    2*(n-q)+(n+q-1)-s-a ≤ -0.09 ∧
    2*(n+q-1)-q ≤ -0.28 ∧
    n-q+7/64+(n+q-1)/2-s ≤ -0.07 := by
  refine ⟨?_, ?_, ?_⟩ <;> linarith

theorem prime_residue_sorted {x y z w q : ℝ}
    (h1 : y ≤ z) (h2 : z ≤ w) (h3 : x+y+z+w=1)
    (h4 : 1-7*x ≤ 3*(0.0103+(7/16)*(q-0.5625))) :
    2*(y+z)+3*y-2 ≤ 0.0103+(7/16)*(q-0.5625) := by
  linarith

end GoldbachCollab.MajorBridge
end
