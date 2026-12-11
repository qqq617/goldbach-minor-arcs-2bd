import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace GoldbachCollab.SpectralEndpointRemainder

/-- The exponents left after comparing the diagonal and squared spectral estimate
    with the target from the second Cauchy inequality. -/
theorem variancePowers (r s : ℚ) :
    let w := r+s
    let h := 2*w-1
    (r+w+h+s) - (3*w-r) = 2*r+s-1 ∧
      2*(h+s)+2*r+5*s - 2*(3*w-r) = 2*r+5*s-2 := by
  dsimp
  constructor <;> ring

theorem switchMargins {r w ε : ℚ} (hr₁ : 7/16-1/1000 ≤ r)
    (hr₂ : r ≤ 7/16) (hw₁ : 1/2 ≤ w) (hw₂ : w ≤ 9/16-ε) (he : 0 < ε) :
    r+w ≤ 1-ε ∧ 7/32+5*w-3*r < 7/4 ∧ 2*r-w < 1/2 := by
  refine ⟨?_, ?_, ?_⟩ <;> linarith

theorem cutoffInLargeColumn {a l ε : ℚ} (ha₁ : 9/32+ε/2 ≤ a)
    (ha₂ : a ≤ 23/64) (hl : l ≤ 1/16) :
    (a+l)+(1/2+l) ≤ 63/64 ∧
      7/32+5*(1/2+l)-3*(a+l) ≤ 2-3*ε/2 ∧
      2*(a+l)-(1/2+l) < 1/2 := by
  refine ⟨?_, ?_, ?_⟩ <;> linarith

theorem cutoffInSmallColumn {a l ε : ℚ} (ha₁ : 23/64 ≤ a)
    (ha₂ : a ≤ 7/16-ε/2) (hl₁ : 0 ≤ l) (hl₂ : l ≤ 1/16) (he : 0 ≤ ε) :
    a+(1/2+l) ≤ 1-ε/2 ∧
      7/32+5*(1/2+l)-3*a ≤ 125/64 ∧ 2*a-(1/2+l) < 1/2 := by
  refine ⟨?_, ?_, ?_⟩ <;> linarith

theorem largestResidualPrime {b m t ε : ℚ} (hm : 1/16-ε < m)
    (hb : b ≤ 1/2) (hs : t+m = b) : t < 7/16+ε := by linarith

theorem twoEndpointPrimes {s t m ε : ℚ} (hm : 1/16-ε < m)
    (hs : 7/32-ε < s) (ht : 7/32-ε < t) (hb : s+t+m ≤ 1/2) :
    s < 7/32+2*ε ∧ t < 7/32+2*ε := by
  constructor <;> linarith

theorem noThreeLargePrimes {s t u ε : ℚ} (he : ε ≤ 1/1000)
    (hs : 7/32-ε < s) (ht : 7/32-ε < t) (hu : 7/32-ε < u) :
    1/2 < s+t+u := by linarith

theorem nearEqualWindow {B H s t : ℚ} (hs : 0 < s) (hB : B < s*t)
    (hh : t ≤ H*s) : B < H*(s*s) := by
  calc
    B < s*t := hB
    _ ≤ s*(H*s) := mul_le_mul_of_nonneg_left hh hs.le
    _ = H*(s*s) := by ring

theorem twoColumnLimits {r s : ℚ} (hw : r+s = 9/16)
    (hd : 2*r+s < 1) (hs : 7/32+2*r+5*s < 2) :
    11/32 < r ∧ r < 7/16 := by constructor <;> linarith

theorem threeColumnLimits {v r₁ r₂ r₃ : ℚ} (hw : r₁+r₂+r₃ = 9/16)
    (hn : r₁ < v) (hd : 2*v+r₂+2*r₃ < 1)
    (hs : 7/32+v+r₁+5*r₂+2*r₃ < 2) :
    r₁+r₃ < 7/16 ∧ r₂ < 7/32 := by constructor <;> linarith

#print axioms variancePowers
#print axioms switchMargins
#print axioms cutoffInLargeColumn
#print axioms cutoffInSmallColumn
#print axioms largestResidualPrime
#print axioms twoEndpointPrimes
#print axioms noThreeLargePrimes
#print axioms nearEqualWindow
#print axioms twoColumnLimits
#print axioms threeColumnLimits

end GoldbachCollab.SpectralEndpointRemainder
