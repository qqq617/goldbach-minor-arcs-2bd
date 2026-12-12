import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

namespace GoldbachCollab.ThreePrimeWindows

theorem scale {a x y z : ℚ} (ha : a ≤ 201/1000) (hl : 199/1000 ≤ a)
    (ht : a+x+y+z = 1) (hxy : x ≤ y) (hy : y ≤ 256/1000) (hz : z ≤ 344/1000) :
    543/1000 ≤ x+z ∧ x+z ≤ 5725/10000 ∧
    199/1000 ≤ x ∧ x ≤ 256/1000 ∧ 2*x+z ≤ 801/1000 := by
  constructor
  · linarith
  constructor
  · linarith
  constructor
  · linarith
  constructor <;> linarith

theorem spectral {x z : ℚ} (h : 2*x+z ≤ 801/1000) (hx : x ≤ 256/1000) :
    -1+7/128+z+5*x/2+max 0 (1/2-2*x)/4 ≤ -(163125/10000000) := by
  rcases le_total 0 (1/2-2*x) with i|i
  · rw [max_eq_right i]
    linarith
  · rw [max_eq_left i]
    linarith

-- b = exponent of u*r0, s = exponent of s0, q = exponent of b_original*e.
def Pass (b s q : ℚ) : Prop :=
  542/1000 ≤ b+s ∧ q+5/10000 ≤ b+s ∧
  2*b+s ≤ 999/1000 ∧ b+3*s ≤ 10855/10000

theorem smallThird {w x q : ℚ} (hw : 586/1000 ≤ w) (hw' : w ≤ 590/1000)
    (hx : 135/1000 ≤ x) (hx' : x ≤ 168/1000) (hq : q ≤ 542/1000) :
    Pass (1-w) x q := by unfold Pass; repeat' first | constructor | linarith

theorem smallFirst {w x e b : ℚ} (hw : 606/1000 ≤ w) (hw' : w ≤ 652/1000)
    (hx : 135/1000 ≤ x) (hx' : x ≤ 168/1000)
    (he : 59/1000 ≤ e) (he' : e ≤ 61/1000) (hb : b ≤ 481/1000)
    (h : 2*(1-w)+x ≤ 938/1000) : Pass (1-w) (x+e) (b+e) := by
  unfold Pass
  repeat' first | constructor | linarith

theorem smallSwitch {w x q : ℚ} (hw : 606/1000 ≤ w)
    (hx : x ≤ 168/1000) (hq : q ≤ 542/1000)
    (h : 938/1000 < 2*(1-w)+x) : Pass (1-w) x q := by
  unfold Pass
  repeat' first | constructor | linarith

theorem middle {b x q : ℚ} (hb : 375/1000 ≤ b) (hb' : b ≤ 405/1000)
    (hx : 168/1000 ≤ x) (hx' : x ≤ 189/1000) (hq : q ≤ 542/1000) :
    Pass b x q := by unfold Pass; repeat' first | constructor | linarith

theorem upperMiddle {b x q : ℚ} (hb : 373/1000 ≤ b) (hb' : b ≤ 395/1000)
    (hx : 189/1000 ≤ x) (hx' : x ≤ 208/1000) (hq : q ≤ 542/1000) :
    Pass b x q := by unfold Pass; repeat' first | constructor | linarith

theorem upperSplit {y z : ℚ} (hy : 256/1000 < y) (hz : 334/1000 < z)
    (hu : z ≤ 344/1000)
    (hw : y+z ≤ 590/1000 ∨ (606/1000 ≤ y+z ∧ y+z ≤ 652/1000)) :
    y ≤ 318/1000 ∧
    (y < 283/1000 → 373/1000 ≤ 1-(y+z) ∧ 1-(y+z) ≤ 394/1000) := by
  rcases hw with h | ⟨h,h'⟩
  · exfalso
    linarith
  constructor
  · linarith
  intro i
  constructor <;> linarith

theorem largeThird {z x q : ℚ} (hz : z ≤ 344/1000)
    (hx : x ≤ 241/1000) (hq : q ≤ 542/1000)
    (h : 5425/10000 ≤ z+x) : Pass z x q := by
  unfold Pass
  repeat' first | constructor | linarith

theorem largeSecond {z x e q : ℚ} (hz : 316/1000 ≤ z)
    (hx : 208/1000 ≤ x) (_hx' : x ≤ 241/1000)
    (he : 59/1000 ≤ e) (he' : e ≤ 61/1000)
    (hq : q ≤ 542/1000) (h : z+x < 5425/10000) : Pass (z+e) x q := by
  unfold Pass
  repeat' first | constructor | linarith

theorem lastGain {b s q : ℚ} (h : Pass b s q) (hs : s ≤ 241/1000) :
    7/64+b+542/1000+4*s+max 0 (1/4-s) ≤ 1986875/1000000 := by
  rw [max_eq_right (show 0 ≤ 1/4-s by linarith)]
  unfold Pass at h
  linarith [h.2.2.2]

end GoldbachCollab.ThreePrimeWindows

#print axioms GoldbachCollab.ThreePrimeWindows.scale
#print axioms GoldbachCollab.ThreePrimeWindows.spectral
#print axioms GoldbachCollab.ThreePrimeWindows.smallThird
#print axioms GoldbachCollab.ThreePrimeWindows.smallFirst
#print axioms GoldbachCollab.ThreePrimeWindows.smallSwitch
#print axioms GoldbachCollab.ThreePrimeWindows.middle
#print axioms GoldbachCollab.ThreePrimeWindows.upperMiddle
#print axioms GoldbachCollab.ThreePrimeWindows.upperSplit
#print axioms GoldbachCollab.ThreePrimeWindows.largeThird
#print axioms GoldbachCollab.ThreePrimeWindows.largeSecond
#print axioms GoldbachCollab.ThreePrimeWindows.lastGain
