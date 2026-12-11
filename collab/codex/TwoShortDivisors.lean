import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Data.Finset.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace GoldbachCollab.TwoShortDivisors

/-- Within a fixed colouring, the prime supports from either copy can be combined. -/
theorem disjointAcrossCopies {α : Type*} [DecidableEq α]
    {red blue j j' d d' : Finset α} (hc : Disjoint red blue)
    (hj : j ⊆ red) (hj' : j' ⊆ red) (hd : d ⊆ blue) (hd' : d' ⊆ blue) :
    Disjoint (j ∪ j') (d ∪ d') := by
  exact hc.mono (Finset.union_subset hj hj') (Finset.union_subset hd hd')

/-- Cancellation of each of the modular inverses in the common-denominator phase. -/
theorem inverseNumerators {Z : Type*} [CommRing Z]
    (h h' j j' d d' v k inv : Z) (unit : (v*j*j'*k)*inv = 1) :
    (v*j*k)*(j'*inv) = 1 ∧ (v*j'*k)*(j*inv) = 1 ∧
    (h*j'*d'-h'*j*d)*inv = h*d'*(j'*inv)-h'*d*(j*inv) := by
  constructor
  · calc
      (v*j*k)*(j'*inv) = (v*j*j'*k)*inv := by ring
      _ = 1 := unit
  constructor
  · calc
      (v*j'*k)*(j*inv) = (v*j*j'*k)*inv := by ring
      _ = 1 := unit
  · ring

theorem diagonalPower (w s p : ℚ) :
    let r := w-s
    let h := 2*w-1
    ((w-p)+r+h+p+s) - (p+3*w-r) = w+r-1-p := by
  dsimp
  ring

theorem spectralBudget (r s p θ : ℚ) :
    let w := r+s
    let h := 2*w-1
    r+2*s+(2*p+2*s)+(w+p) = 3*p+2*r+5*s ∧
    1+(h+p+s)+2*p+2*s = 3*p+2*r+5*s ∧
    2*(h+p+s)+(3*p+2*r+5*s)+θ-2*(p+3*w-r) = θ+3*p+5*w-3*r-2 := by
  dsimp
  refine ⟨?_, ?_, ?_⟩ <;> ring

theorem compactRange {w p r δ : ℚ} (hw : w = 1/2+p) (hp : p ≤ 1/16)
    (hr₁ : 13/32+δ ≤ r) (hr₂ : r ≤ 1/2-δ) :
    w+r-1-p ≤ -δ ∧ 7/32+3*p+5*w-3*r-2 ≤ -3*δ := by
  constructor <;> linarith

theorem singleLargePrime {w p r ε : ℚ} (hw : w = 1/2+p) (hp : p ≤ 1/16)
    (he : ε ≤ 1/1000) (hr₁ : 7/16-2*ε ≤ r) (hr₂ : r ≤ 7/16+ε) :
    w+r-1-p ≤ -(123/2000) ∧ 7/32+3*p+5*w-3*r-2 ≤ -(351/4000) := by
  constructor <;> linarith

theorem originalPrimePair {w p r : ℚ} (hw : w = 1/2+p) (hp : p ≤ 1/16)
    (hr₁ : 479/1000 ≤ r) (hr₂ : r ≤ 481/1000) :
    w+r-1-p ≤ -(19/1000) ∧ 7/32+3*p+5*w-3*r-2 ≤ -(873/4000) := by
  constructor <;> linarith

/-- The upper and lower dispersion ranges overlap for the complementary
    block left by the ordered small-prime prefix. -/
theorem prefixCover {r η : ℚ} (hη : η ≤ 1/1000) (hη₀ : 0 < η)
    (hr₁ : 3/10-η ≤ r) (hr₂ : r ≤ 1/2-η) :
    (9/32 < r ∧ r < 7/16) ∨ (13/32 < r ∧ r < 1/2) := by
  by_cases h : r ≤ 27/64
  · left
    constructor <;> linarith
  · right
    constructor <;> linarith

theorem upperQuarterWindow {s t η : ℚ} (hs : 1/4-η < s)
    (hb : s+t ≤ 1/2) : t < 1/4+η := by linarith

#print axioms disjointAcrossCopies
#print axioms inverseNumerators
#print axioms diagonalPower
#print axioms spectralBudget
#print axioms compactRange
#print axioms singleLargePrime
#print axioms originalPrimePair
#print axioms prefixCover
#print axioms upperQuarterWindow

end GoldbachCollab.TwoShortDivisors
