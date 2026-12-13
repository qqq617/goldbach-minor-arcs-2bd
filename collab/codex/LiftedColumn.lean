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

/-! Finite parts of notes 336–337. All decimal endpoints are exact. -/

theorem lift_unit_phase {c g d x v : ℤ}
    (hx : g*x ≡ d [ZMOD c]) (hv : d*v ≡ 1 [ZMOD c]) :
    x*(g*v) ≡ 1 [ZMOD c] := by
  rw [show x*(g*v)=g*x*v by ring]
  exact (hx.mul_right v).trans hv

theorem lift_unit_unique {c g d x y v : ℤ}
    (hx : g*x ≡ d [ZMOD c]) (hy : g*y ≡ d [ZMOD c])
    (hv : g*v ≡ 1 [ZMOD c]) :
    x ≡ y [ZMOD c] := by
  calc
    _ = 1*x := by ring
    _ ≡ g*v*x [ZMOD c] := hv.symm.mul_right x
    _ = g*x*v := by ring
    _ ≡ g*y*v [ZMOD c] := (hx.trans hy.symm).mul_right v
    _ = g*v*y := by ring
    _ ≡ 1*y [ZMOD c] := hv.mul_right y
    _ = y := by ring

theorem lift_unit_majorant {ι : Type*} (s : Finset ι) (W : ι → ℝ)
    {i : ι} (hi : i ∈ s) (v : ℝ) (he : v = W i) :
    v^2 ≤ ∑ j ∈ s, (W j)^2 := by
  rw [he]
  exact Finset.single_le_sum (f := fun j => (W j)^2) (fun j _ => sq_nonneg (W j)) hi

theorem lift_poisson_first {a c x y i j d g : ℤ}
    (hx : x ≡ a*y [ZMOD c]) (hi : a*i ≡ 1 [ZMOD c])
    (hd : d ≡ g*x [ZMOD c]) :
    j*d*i ≡ g*j*y [ZMOD c] := by
  calc
    _ ≡ j*(g*(a*y))*i [ZMOD c] := ((hd.trans (hx.mul_left g)).mul_left j).mul_right i
    _ = (a*i)*(g*j*y) := by ring
    _ ≡ 1*(g*j*y) [ZMOD c] := hi.mul_right _
    _ = _ := by ring

theorem lift_poisson_second {a c s r d u j : ℤ}
    (hd : d*s ≡ c [ZMOD a]) (hc : c*u ≡ 1 [ZMOD a])
    (hr : s*r ≡ 1 [ZMOD a]) :
    j*d*u ≡ j*r [ZMOD a] := by
  have hl := (hd.mul_right u).trans hc
  calc
    _ = 1*(j*d*u) := by ring
    _ ≡ s*r*(j*d*u) [ZMOD a] := hr.symm.mul_right _
    _ = d*s*u*(j*r) := by ring
    _ ≡ 1*(j*r) [ZMOD a] := hl.mul_right _
    _ = _ := by ring

theorem lift_poisson_inverse {a c x y v : ℤ}
    (hx : x ≡ a*y [ZMOD c]) (hv : x*v ≡ 1 [ZMOD c]) :
    y*(a*v) ≡ 1 [ZMOD c] := by
  rw [show y*(a*v)=a*y*v by ring]
  exact (hx.symm.mul_right v).trans hv

theorem lift_two_hecke {A g m n v u d : ℤ}
    (hA : A=v*(d*m)) (hg : g=u*(d*n)) :
    A*g=(v*u*d^2)*(m*n) := by
  rw [hA,hg]
  ring

theorem lift_harmonic_weight {b u J J₁ : ℝ} (hu : 0 < u) (hJ : J=b*u*J₁) :
    b*J₁=J/u := by
  apply (eq_div_iff hu.ne').2
  rw [hJ]
  ring

theorem lift_fixed_index {D B Y : ℝ} (hb : 0 ≤ B) (hD : D ≤ Y) (hy : 0 ≤ Y) :
    (7/32)*min D (2*B)-B ≤ 0 ∧ (7/32)*min D (2*B)-Y/2 ≤ 0 ∧
    D-min D (2*B) ≤ max 0 (Y-2*B) := by
  have h1 := min_le_left D (2*B)
  have h2 := min_le_right D (2*B)
  refine ⟨by linarith, by linarith, ?_⟩
  rcases le_total D (2*B) with h|h
  · rw [min_eq_left h, sub_self]
    exact le_max_left _ _
  · rw [min_eq_right h]
    exact le_trans (by linarith : D-2*B ≤ Y-2*B) (le_max_right _ _)

theorem lift_large_ratio {a h D V : ℝ}
    (hd : 0.0795 ≤ D) (hv : 0 ≤ V) (hs : a+h ≤ 0.1561) :
    (7/32)*(D-0.0795)+a+h-2*(D+V) ≤ -0.0029 ∧
    (7/32)*(D-0.0795)-(D+V) ≤ -0.0795 := by
  constructor <;> linarith

theorem lift_small_q {x n s q h : ℝ}
    (hx : 1.9997 ≤ 2*q+6*x+7/96)
    (hn : 0.5705 ≤ n) (hn' : 3*n ≤ 2*(1-x))
    (hs : 0.281 ≤ s) (hs' : 2*s ≤ n)
    (hq' : q ≤ 0.5347) (hh : h=n+q-1) :
    1/4+(n-q)/4-s ≤ 0 ∧ s/4-h ≤ 0 ∧
    n+(3/2)*s-1+max 0 (10*s-27*h)/134 ≤ -0.00004 := by
  refine ⟨by linarith, by linarith, ?_⟩
  rcases le_total (0:ℝ) (10*s-27*h) with h0|h0
  · rw [max_eq_right h0]
    linarith
  · rw [max_eq_left h0]
    linarith

theorem lift_scale_input {n s q a h f r : ℝ}
    (hn : 0.5705 ≤ n) (hn' : n ≤ 0.5776)
    (hs : 0.281 ≤ s) (hs' : 2*s ≤ n) (hq : 0.5347 ≤ q) (hq' : q ≤ 0.5625)
    (ha : 0 ≤ a) (ha' : a ≤ 0.016)
    (hc : (279/64)*a+s/4-h ≤ -0.0001)
    (hh : h=n+q-1) (hf : f=n-q) (hr : r=s-h) :
    0.4*s ≤ r ∧ r ≤ 0.65*s ∧ a ≤ 0.06*s ∧
    7*a-h ≤ -0.028 ∧ 7*a-r ≤ -0.028 ∧
    a+(7/32)*(h+s)-h ≤ -0.002 ∧
    3*a+(7/32)*s-(25/32)*r ≤ -0.0005 ∧ a+h ≤ 0.1561 ∧
    0.081 ≤ 4*s-1-f ∧ (1+f)/2-2*s+a+(7/32)*0.0795 ≤ -0.007 ∧
    a-(25/32)*h ≤ -0.065 ∧
    2*f+h-s-a ≤ -0.082 ∧ 2*h-q ≤ -0.28 ∧ f+7/64+h/2-s ≤ -0.05 := by
  refine ⟨?_,?_,?_,?_,?_,?_,?_,?_,?_,?_,?_,?_,?_,?_⟩ <;> linarith

theorem lift_scale_choice (n s : ℝ) :
    0.0001 ≤ max 0.0001 (2*n+3*s-2+0.00005) ∧
    n+1.5*s-1-max 0.0001 (2*n+3*s-2+0.00005)/2 ≤ -0.000025 := by
  exact ⟨le_max_left _ _, by linarith [le_max_right (0.0001:ℝ) (2*n+3*s-2+0.00005)]⟩

theorem lift_scale_residual {x y z w n q a : ℝ}
    (hx : 1.9997 ≤ 2*q+6*x+7/96) (hx' : 0.13392 ≤ x)
    (hsum : x+y+z+w=1) (hy : y ≤ z) (hz : z ≤ w) (hn : n=y+z)
    (hn' : 0.5705 ≤ n) (hq' : q ≤ 0.5625)
    (ha : a=max 0.0001 (2*n+3*y-2+0.00005))
    (hfail : (0.016 < a) ∨ (n-q < a+0.00005) ∨
      (-0.0001 < (279/64)*a+y/4-(n+q-1))) :
    0.5505 < q ∧ x < 0.13763 ∧ 0.5749 < n ∧ 0.2869 < y := by
  have hns : 2*y ≤ n := by linarith
  have hnx : 3*n ≤ 2*(1-x) := by linarith
  have hnz : 2*n+x-1 ≤ y := by linarith
  rcases le_total (0.0001:ℝ) (2*n+3*y-2+0.00005) with h|h
  · rw [max_eq_right h] at ha
    rcases hfail with h1|h1|h1 <;> refine ⟨?_,?_,?_,?_⟩ <;> linarith
  · rw [max_eq_left h] at ha
    rcases hfail with h1|h1|h1 <;> exfalso <;> linarith

end GoldbachCollab.MajorBridge
end
