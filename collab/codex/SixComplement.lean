import Mathlib.NumberTheory.ArithmeticFunction.Moebius
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/-! Note 326. A single left prime against the complementary right divisor. -/
noncomputable section
open Finset ArithmeticFunction
namespace GoldbachCollab.MajorBridge


def sixRegion (x y z t u w q p e : ℝ) : Prop :=
  0.1336 ≤ x ∧ x ≤ y ∧ y ≤ z ∧ z ≤ t ∧ t ≤ u ∧ u ≤ 0.189 ∧ u ≤ w ∧
  x+y+z+t+u+w = 1 ∧ q = p+e ∧ 0.5495 ≤ q ∧ q ≤ 0.5625 ∧ p ≤ 0.5 ∧ e ≤ 0.0625 ∧
  0.2365 ≤ w ∧ w ≤ 0.265 ∧ t+u+w ≤ q+0.00021 ∧ 0.52 ≤ x+y+w ∧
  q+1.0079 ≤ 3*(x+y+w) ∧ 2.6*w+2*p-e ≤ 1.5993

def sixLeft (w q f : ℝ) : Prop :=
  0.0001 ≤ f ∧ 3*f+2*q-w ≤ 0.9999 ∧ q+f+1.5*w ≤ 0.9999 ∧
  q+1.25*f+0.5*w ≤ 0.7499

def sixRight (B q s : ℝ) : Prop :=
  q+0.0001 ≤ B+s ∧ 2*B+s ≤ 0.9999 ∧ 2*B+q+2*s ≤ 1.9999 ∧
  B+q+4*s+7/96 ≤ 1.9999 ∧ B+q+4*s+7/96+4/3*(0.25-s) ≤ 1.9999

variable {x y z t u w q p e d : ℝ}

theorem six_left_checks {f : ℝ} (ha : 0.2365 ≤ w) (hb : w ≤ 0.265)
    (hc : 0.5495 ≤ q) (hd : q ≤ 0.5625) (hs : sixLeft w q f) :
    let h := 2*q+f-1
    f ≤ 0.056 ∧ h ≥ 0.0991 ∧ h ≤ 0.172 ∧ 2*f+h-w ≤ -0.0001 ∧
    1.5*(q+f)-1 ≤ -0.085 ∧ 2*h-q ≤ -0.21 ∧ 10*w ≤ 27*h ∧ w/4 ≤ h ∧
    7/64+f+h/2-w ≤ -0.0089 ∧
    q+f+1.5*w-1+max 0 (0.25+f/4-w) ≤ -0.0001 := by
  rcases hs with ⟨_,_,_,_⟩
  dsimp
  refine ⟨?_,?_,?_,?_,?_,?_,?_,?_,?_,?_⟩
  all_goals try linarith
  rw [max_def]; split <;> linarith

theorem six_left_range (h : sixRegion x y z t u w q p e) :
    0.1457 ≤ z ∧ z ≤ 0.16 ∧ 0.487 ≤ p ∧ 0.0495 ≤ e ∧
    w+x ≤ 0.412 ∧ 0.274 ≤ x+y ∧ x+y ≤ 0.3054 := by
  rcases h with ⟨_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_⟩
  refine ⟨?_,?_,?_,?_,?_,?_,?_⟩ <;> linarith

theorem six_smooth_split (h : sixRegion x y z t u w q p e)
    (hb : d ≤ 0.162) (hc : 0.9999 ≤ 3*w+d+e) :
    sixLeft w q (w-d-e) := by
  rcases h with ⟨_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_⟩
  refine ⟨?_,?_,?_,?_⟩ <;> linarith

theorem six_quarter (h : sixRegion x y z t u w q p e)
    (ha : 0.119 ≤ d) (hb : d ≤ 0.125) :
    sixLeft w q (x+y+w-p) ∨ sixLeft w q (x+w+d-p) := by
  rcases h with ⟨_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_⟩
  rcases le_total (x+w+d) (p+0.0001) with h1 | h1
  · left; refine ⟨?_,?_,?_,?_⟩ <;> linarith
  · right; refine ⟨?_,?_,?_,?_⟩ <;> linarith

theorem six_prime_band (h : sixRegion x y z t u w q p e)
    (ha : 0.246 ≤ d) (hb : d ≤ 0.254) :
    let B := x+y+e
    q+0.0001 ≤ B+d ∧ 2*B+d ≤ 0.9999 ∧ 2*B+q+2*d ≤ 1.9999 ∧
    5*(B+d-q) ≤ 2*d-0.0001 ∧ 0.32*d+0.0001 ≤ 2*q-1 ∧
    B+q+4*d+7/160+1.6*max 0 (0.25-d) ≤ 1.9999 := by
  rcases h with ⟨_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_⟩
  dsimp
  refine ⟨?_,?_,?_,?_,?_,?_⟩
  all_goals try linarith
  rw [max_def]; split <;> linarith

theorem six_main_choices (h : sixRegion x y z t u w q p e)
    (ha : 0.161 ≤ d) (hb : d ≤ 0.246) :
    sixLeft w q (x+y+w-p) ∨ sixLeft w q (w-d-e) ∨ sixRight (w+u) q d ∨
    sixLeft w q (w+x+d-q) ∨ sixRight (x+u+e) q d ∨ sixRight (x+y+e) q d := by
  rcases h with ⟨_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_,_⟩
  rcases le_total (d+e+0.0001) w with h1 | h1
  · right; left; refine ⟨?_,?_,?_,?_⟩ <;> linarith
  rcases le_total (w+x+d) (q+0.0001) with h2 | h2
  · rcases le_total (2*(w+u)+d) 0.9999 with h3 | h3
    · right; right; left; refine ⟨?_,?_,?_,?_,?_⟩ <;> linarith
    · left; refine ⟨?_,?_,?_,?_⟩ <;> linarith
  right; right; right
  rcases le_total (x+u+d) (p+0.0001) with h3 | h3
  · left; refine ⟨?_,?_,?_,?_⟩ <;> linarith
  right
  rcases le_total (x+y+d) (p+0.0001) with h4 | h4
  · left; refine ⟨?_,?_,?_,?_,?_⟩ <;> linarith
  · right; refine ⟨?_,?_,?_,?_,?_⟩ <;> linarith

theorem six_smooth_small {r : ℝ} (ha : 0.1457 ≤ r) (hb : r ≤ 0.16)
    (hc : e ≤ 0.0625) (_hd : 0 ≤ d) (he : d ≤ 0.14) (hp : p ≤ 0.5) :
    d-r ≤ -0.0057 ∧
    (d ≤ 0.05 → 3*r+4*e+d+7/64+0.25-(r+e) ≤ 0.98) ∧
    (0.05 ≤ d → 3*r+4*e+d+0.5-2*(r+e)+max 0 (r+e+2*p-2*d-1) ≤ 0.958) := by
  refine ⟨by linarith,fun _ => by linarith,?_⟩
  intro
  rw [max_def]; split <;> linarith

theorem six_smooth_large (ha : 0.2365 ≤ w) (hb : w ≤ 0.265)
    (hc : e ≤ 0.0625) (hd : 0.14 ≤ d) (he : d ≤ 0.162)
    (hp : p ≤ 0.5) (hl : 3*w+d+e ≤ 0.9999) :
    d+e-w ≤ -0.012 ∧
    3*w+d+e+max 0 (0.5-2*w)+max 0 (w+2*p-2*d-1) ≤ 0.9999 := by
  refine ⟨by linarith,?_⟩
  rw [max_def,max_def]; split <;> split <;> linarith

theorem six_three_slots (_ha : 0.487 ≤ p) (hb : p ≤ 0.5)
    (hc : x ≤ y) (hd : y ≤ z) (he : z ≤ t) (hf : x+y+z+t = p)
    (hg : 0.246 < x+y) :
    0.119 < x ∧ x ≤ 0.125 := by
  constructor <;> linarith

theorem six_band_lower (ha : p ≤ 0.5) (hb : 0.0495 ≤ e) (hc : w ≤ 0.2495) :
    2.6*w+2*p-e ≤ 1.5993 := by
  linarith

end GoldbachCollab.MajorBridge
end
