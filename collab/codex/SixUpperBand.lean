import Mathlib.NumberTheory.ArithmeticFunction.Moebius
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/-! Note 324. Two large slots and the count in the logarithmic band. -/
noncomputable section
open Finset ArithmeticFunction
namespace GoldbachCollab.MajorBridge

theorem six_upper_aux_choose {x y z t u w q : ℝ}
    (hx : 0.1336 ≤ x) (hy : x ≤ y) (hz : y ≤ z) (ht : z ≤ t)
    (hu : t ≤ u) (hw : u ≤ w) (hs : x+y+z+t+u+w = 1)
    (hq : q ≤ 0.5625) (hb : 0.9998 ≤ u+w+q) :
    x+u+w ≤ 0.5992 ∧ q+0.0084 ≤ x+u+w ∧ t ≤ 0.2 := by
  exact ⟨by linarith,by linarith,by linarith⟩

theorem six_upper_band {x y z t u w q : ℝ}
    (hx : 0.1336 ≤ x) (hy : x ≤ y) (hz : y ≤ z) (ht : z ≤ t)
    (hu : 0.205 ≤ u) (hw : u ≤ w) (hs : x+y+z+t+u+w = 1)
    (hq : q ≤ 0.5625) (hb : 0.9998 ≤ u+w+q) :
    let n := z+t+w
    0.5 ≤ n ∧ n ≤ 0.5278 ∧ 0.21865 ≤ w ∧ w ≤ 0.2606 ∧
    3*n-q+3*0.0625-1-w ≤ -0.0239 := by
  dsimp
  refine ⟨?_,?_,?_,?_,?_⟩ <;> linarith

theorem six_upper_spectrum {w ν η π : ℝ}
    (hw : w ≤ 0.2606) (hn : ν ≤ 0.5278) (he : η ≤ 0.0625)
    (hq : 0.529 ≤ π+η) (hq' : π+η ≤ 0.5625) (hf : 0 ≤ ν-π) :
    let h := ν+π+2*η-1
    let f := ν-π
    0.058 ≤ h ∧ h ≤ 0.1528 ∧ f ≤ 0.0613 ∧
    3/2*(ν+η)-1 ≤ -0.114 ∧ 2*h-(π+η) ≤ -0.25 ∧
    ν+η+1.5*w-1+7/64+f+h/2-w ≤ -0.012 ∧
    ν+η+1.5*w-1+max 0 (1/4+f/4-w) ≤ -0.014 ∧
    (10*w-27*h+40*max 0 (w/4-h))/134 ≤ 0.01 := by
  dsimp
  refine ⟨?_,?_,?_,?_,?_,?_,?_,?_⟩
  all_goals try linarith
  all_goals rw [max_def]; split <;> linarith

theorem six_upper_plain {w ν η : ℝ} (hw : w ≤ 0.24)
    (hn : ν ≤ 0.5278) (he : η ≤ 0.0625) :
    ν+η+3/2*w-1+7/192+2/3*(1/4-w) ≤ -0.0065 := by
  linarith

theorem six_upper_near {x y z t u w R : ℝ}
    (hy : x ≤ y) (hz : y ≤ z) (ht : z ≤ t)
    (hw : u ≤ w) (h : z+t+w ≤ x+y+u+R) :
    t-x ≤ R ∧ w-u ≤ R := by
  exact ⟨by linarith,by linarith⟩

theorem six_upper_near_root {n B b p R C : ℝ}
    (hn : B-C ≤ n) (hb : b ≤ B/2) (hp : n/2 ≤ p) (hr : p ≤ b+R) :
    p-(n-p) ≤ 2*R+C ∧ B/2-b ≤ R+C/2 := by
  exact ⟨by linarith,by linarith⟩

theorem six_upper_paired {x y z t u w q : ℝ}
    (_hx : 0.1336 ≤ x) (hy : x ≤ y) (hz : y ≤ z) (ht : z ≤ t)
    (hu : t ≤ u) (hs : x+y+z+t+u+w = 1)
    (hq : q ≤ 0.5625) (hb : 0.9998 ≤ x+w+q)
    (hl : 2-0.0003 ≤ 2*q+6*x+7/96) :
    let n := x+y+w
    0.5504 ≤ q ∧ 0.2966 ≤ w ∧ 0.0084 ≤ n-q ∧
    n-q ≤ 0.03662 ∧ n ≤ 0.5992 ∧ 3/2*(x+y) ≤ z+t+u := by
  dsimp
  refine ⟨?_,?_,?_,?_,?_,?_⟩ <;> linarith

theorem six_upper_correction {x y z t u w : ℝ}
    (hy : x ≤ y) (hz : y ≤ z) (ht : z ≤ t) (hu : t ≤ u)
    (hw : 0.2774 ≤ w) (hs : x+y+z+t+u+w = 1) :
    0.56644 ≤ t+u+w := by
  linarith

end GoldbachCollab.MajorBridge
end
