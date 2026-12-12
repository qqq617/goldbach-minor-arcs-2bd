import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace GoldbachCollab.LongVariableSquareRoot

theorem crossNumerator (A w h k a b : ℤ) :
    A*h*w*b - A*k*w*a = A*(h*b-k*a)*w := by ring

theorem parityPair {x y : ℤ} (heq : x = y) (hz : x+y = 0) : x = 0 := by
  linarith

theorem rootCut {α : ℚ} (ha : 199/1000 ≤ α) :
    (1-α)/2 ≤ 801/2000 ∧ 801/2000 < (401/1000 : ℚ) := by constructor <;> linarith

theorem rangeFromPoisson {ν δ w h : ℚ} (hn : ν ≤ 201/1000) (hd : δ ≤ 401/1000)
    (hw : w ≤ 542/1000) (hl : 0 ≤ h) (hf : h ≤ 1/2000+ν+δ+w-1) :
    1/4 < δ ∧ h ≤ 289/2000 := by constructor <;> linarith

theorem distinctLengths {ν h : ℚ} (hn : 199/1000 ≤ ν) (hh : h ≤ 146/1000) :
    h < ν ∧ h+ν < 2*ν ∧ (1+7/32)*h < ν ∧ (7/32+1/100)*(h+ν) < ν := by
  constructor
  · linarith
  constructor
  · linarith
  constructor <;> linarith

theorem spectrumNormalization (ν δ w h θ : ℚ) :
    let base := θ + 2*ν + 2*h - 2*(δ+w+2*ν)
    base + (δ+w+4*ν) = θ + 2*ν + 2*h - δ - w ∧
    base + (1+h+3*ν) = 1+θ+ν+3*h-2*δ-2*w ∧
    base + (2*w+h+ν) = θ+3*h-2*δ-ν := by
  dsimp
  constructor
  · ring
  constructor <;> ring

theorem threeMargins {ν δ w h : ℚ}
    (hn : ν ≤ 201/1000) (hd : δ ≤ 401/1000)
    (hw : w ≤ 542/1000) (hf : h ≤ 1/2000+ν+δ+w-1) :
    7/32+2*ν+2*h-δ-w ≤ -(133/4000) ∧
    1+7/32+ν+3*h-2*δ-2*w ≤ -(131/4000) ∧
    7/32+3*h-2*δ-ν ≤ -(169/4000) := by
  constructor
  · linarith
  constructor <;> linarith

theorem tripleSurvives {x y z : ℚ}
    (hx : 2*x < x+y+z) (hy : 2*y < x+y+z) (hz : 2*z < x+y+z) :
    x+y+z < 2*(x+y) ∧ x+y+z < 2*(x+z) ∧ x+y+z < 2*(y+z) := by
  constructor
  · linarith
  constructor <;> linarith

end GoldbachCollab.LongVariableSquareRoot

#print axioms GoldbachCollab.LongVariableSquareRoot.crossNumerator
#print axioms GoldbachCollab.LongVariableSquareRoot.parityPair
#print axioms GoldbachCollab.LongVariableSquareRoot.rootCut
#print axioms GoldbachCollab.LongVariableSquareRoot.rangeFromPoisson
#print axioms GoldbachCollab.LongVariableSquareRoot.distinctLengths
#print axioms GoldbachCollab.LongVariableSquareRoot.spectrumNormalization
#print axioms GoldbachCollab.LongVariableSquareRoot.threeMargins
#print axioms GoldbachCollab.LongVariableSquareRoot.tripleSurvives
