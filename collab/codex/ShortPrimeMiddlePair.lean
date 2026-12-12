import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

/-! Note 303. Local exponents, including the very short part of the difference. -/
namespace GoldbachCollab.MajorBridge

noncomputable def MiddleLoss (s h : ℝ) : ℝ :=
  max 0 (min (2*h/3) ((10*s-27*h+40*max 0 (s/4-h))/67))/2

noncomputable def MiddleSpec (n s q r : ℝ) : ℝ :=
  n+r+3*s/2-1+max 0 (1/4+(n-q+r)/4-s)+MiddleLoss s (n+q+r-1)

theorem marked_low_costs {x p q : ℝ} (hx : x ≤ 173/1000) (hp : 111/256 ≤ p)
    (he : -2+7/96+2*q+6*x ≤ 0) :
    let k := 4*x+2*p-1
    let h := x+p+q-1
    (-2+2*q+6*x+7*k/32-h ≤ -(17/10000) ∧
    -2+2*q+6*x+7/96+7*(k-2*x)/32-h ≤ -(44/10000)) := by
  dsimp
  exact ⟨by linarith, by linarith⟩

theorem marked_frequency {x p q : ℝ} (hx : 167/1250 ≤ x) (hx' : x ≤ 173/1000)
    (hp : 111/256 ≤ p) (hp' : p ≤ 1/2) (hq : p ≤ q) (hq' : q ≤ 9/16) :
    7875/10000000 ≤ x+p+q-1 ∧ 2*(x+p+q-1)-p ≤ -(29/1000) ∧
    q+x-1 ≤ -(2645/10000) := by
  repeat' first | apply And.intro | linarith

theorem middle_uniform {n r q s : ℝ} (hs : 219/1000 ≤ s) (hn : n+r ≤ 58/100)
    (hq : q ≤ 9/16) (hq' : 111/256 ≤ q)
    (hd : 2*(n-q+r)+(n+q+r-1)-s ≤ -(1/1000)) :
    n-q+r ≤ 147/1000 ∧ n+q+r-1 ≤ 1425/10000 ∧
    3*(n+r)/2-1 ≤ -(13/100) ∧ 2*(n+q+r-1)-q ≤ -(27/100) ∧
    (n-q+r)+(n+q+r-1)-s ≤ -(15/10000) ∧
    7/64+(n-q+r)+(n+q+r-1)/2-s ≤ -(625/1000000) := by
  repeat' first | apply And.intro | linarith

theorem middle_loss_direct {s h : ℝ} (hh : 0 ≤ h) : MiddleLoss s h ≤ h/3 := by
  unfold MiddleLoss
  have hm : max 0 (min (2*h/3) ((10*s-27*h+40*max 0 (s/4-h))/67)) ≤ 2*h/3 :=
    max_le (by linarith) (min_le_left _ _)
  linarith

theorem middle_loss_alternative (s h : ℝ) :
    MiddleLoss s h ≤ max 0 (max ((10*s-27*h)/134) ((20*s-67*h)/134)) := by
  unfold MiddleLoss
  have h₀ := le_max_left (0:ℝ) (max ((10*s-27*h)/134) ((20*s-67*h)/134))
  have h₁ := le_max_right (0:ℝ) (max ((10*s-27*h)/134) ((20*s-67*h)/134))
  apply div_le_iff₀ (by norm_num : (0:ℝ) < 2) |>.mpr
  apply max_le (by linarith)
  apply le_trans (min_le_right _ _)
  rcases le_total 0 (s/4-h) with h₂|h₂
  · rw [max_eq_right h₂]
    linarith [le_max_right ((10*s-27*h)/134) ((20*s-67*h)/134)]
  · rw [max_eq_left h₂]
    linarith [le_max_left ((10*s-27*h)/134) ((20*s-67*h)/134)]

theorem middle_pair_envelope {x y z w q : ℝ} (ht : x+y+z+w ≤ 1)
    (hy : y ≤ z) (hz : z ≤ w) (hq : q ≤ 21/40) (hp : 111/256 ≤ q)
    (he : 173/1000 ≤ x ∨ 2-3/10000 ≤ 2*q+6*x+7/96) :
    146/1000 ≤ x ∧ 2*y ≤ y+z ∧ y+z ≤ 2*(1-x)/3 ∧ y+z ≤ 57/100 ∧
    3*(y+z)-q-1-y ≤ -(9/1000) := by
  have hx : 146/1000 ≤ x := by rcases he with h|h <;> linarith
  repeat' first | apply And.intro | linarith

theorem middle_pair_spectral {n s x q : ℝ} (hs : 2*s ≤ n)
    (hn : n ≤ 2*(1-x)/3) (hh : 0 ≤ n+q-1)
    (hq : q ≤ 21/40) (he : 173/1000 ≤ x ∨ 2-3/10000 ≤ 2*q+6*x+7/96) :
    MiddleSpec n s q 0 ≤ -(1/1000) := by
  have hm : max 0 (1/4+(n-q+0)/4-s) ≤ n/2-s := max_le (by linarith) (by linarith)
  have hd := middle_loss_direct (s:=s) (h:=n+q+0-1) (by linarith)
  unfold MiddleSpec
  rcases he with hx|hx
  · linarith
  rcases le_total q (489/1000) with h|h
  · linarith
  have ha := middle_loss_alternative s (n+q+0-1)
  have hbound : max 0 (max ((10*s-27*(n+q+0-1))/134) ((20*s-67*(n+q+0-1))/134)) ≤
      1-3*n/2-s/2-1/1000 :=
    max_le (by linarith) (max_le (by linarith) (by linarith))
  linarith

end GoldbachCollab.MajorBridge
