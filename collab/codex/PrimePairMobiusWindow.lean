import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Data.Int.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace GoldbachCollab.PrimePairMobiusWindow

/-- The unweighted cofactor has the form e*t precisely on this residue row. -/
theorem divisorRow (A a v b e : ℤ) :
    (∃ t : ℤ, A = a*v + b*(e*t)) ↔ b*e ∣ A-a*v := by
  constructor
  · rintro ⟨t, h⟩
    exact ⟨t, by rw [h]; ring⟩
  · rintro ⟨t, h⟩
    refine ⟨t, ?_⟩
    calc
      A = a*v + (A-a*v) := by ring
      _ = a*v + b*(e*t) := by rw [h]; ring

theorem linePreservesShift (a b c v k : ℤ) :
    a*(v-c*k) + c*(b+a*k) = a*v+c*b := by ring

/-- If the two linear forms vanish at the same residue, so does the shift. -/
theorem commonRootDividesShift (a b c v k p : ℤ)
    (hb : p ∣ b+a*k) (hv : p ∣ v-c*k) : p ∣ a*v+c*b := by
  obtain ⟨s, hs⟩ := hb
  obtain ⟨t, ht⟩ := hv
  refine ⟨a*t+c*s, ?_⟩
  calc
    a*v+c*b = a*(v-c*k)+c*(b+a*k) := (linePreservesShift _ _ _ _ _).symm
    _ = _ := by rw [ht, hs]; ring

theorem progressionMargin {α β γ : ℚ}
    (ha : α ≤ 201/1000) (hb : β ≤ 481/1000) (he : γ ≤ 61/1000) :
    257/1000 ≤ 1-α-β-γ := by linarith

theorem originalDivisorRange {β γ : ℚ}
    (hb : 479/1000 ≤ β) (hlo : 59/1000 ≤ γ) (hhi : γ ≤ 61/1000) :
    1/2-β < γ ∧ γ < 1/16 ∧ 15/32 < β := by
  constructor
  · linarith
  constructor <;> linarith

theorem momentAndSieveMargins {α β γ : ℚ}
    (ha : α ≤ 201/1000) (hlo : 479/1000 ≤ β)
    (hhi : β ≤ 481/1000) (he : γ ≤ 61/1000) :
    4*γ < 1-β ∧ 2/100 < β-α := by constructor <;> linarith

theorem primeAndModulusSeparation {α β γ : ℚ}
    (ha : α ≤ 201/1000) (hb : β ≤ 481/1000) (he : γ ≤ 61/1000) :
    β < 63/64-α ∧ γ < (1-α)/2 := by constructor <;> linarith

end GoldbachCollab.PrimePairMobiusWindow

#print axioms GoldbachCollab.PrimePairMobiusWindow.divisorRow
#print axioms GoldbachCollab.PrimePairMobiusWindow.linePreservesShift
#print axioms GoldbachCollab.PrimePairMobiusWindow.commonRootDividesShift
#print axioms GoldbachCollab.PrimePairMobiusWindow.progressionMargin
#print axioms GoldbachCollab.PrimePairMobiusWindow.originalDivisorRange
#print axioms GoldbachCollab.PrimePairMobiusWindow.momentAndSieveMargins
#print axioms GoldbachCollab.PrimePairMobiusWindow.primeAndModulusSeparation
