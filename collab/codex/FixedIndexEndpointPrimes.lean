import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace GoldbachCollab.FixedIndexEndpointPrimes

/-- Relative exponents after restoring the second Poisson prefactor,
    the number of prime pairs, and both spectral square norms. -/
theorem relativeExponents (w s θ : ℚ) :
    let h := 2*w-1
    let common := w+(5/2)*s+(1/4-s)+h/2-(2*w+s)
    common+h = 2*w+s/2-5/4 ∧
      common+h/2+θ*s = w+(1/2+θ)*s-3/4 := by
  dsimp
  constructor <;> ring

theorem fullWindowSpectral {w s : ℚ} (hw : w ≤ 9/16) (hs : s ≤ 231/1000) :
    2*w+s/2-5/4 ≤ -(19/2000) ∧
      w+(1/2+7/64)*s-3/4 ≤ -(2991/64000) := by
  constructor <;> linarith

theorem compactWindowSpectral {w s δ : ℚ} (hw : w ≤ 9/16)
    (hs : s ≤ 1/4-δ) (hd : 0 ≤ δ) :
    2*w+s/2-5/4 ≤ -δ/2 ∧ w+(1/2+7/64)*s-3/4 ≤ -(9/256) := by
  constructor <;> linarith

theorem diagonalMargins {w s δ : ℚ} (hw : w ≤ 9/16)
    (hs : 1/8+δ ≤ s) (hd : 0 ≤ δ) :
    let h := 2*w-1
    h-s ≤ -δ ∧ 2*h-s-w/2 ≤ -(5/32) ∧ 2*h-w-s ≤ -(7/16) := by
  dsimp
  refine ⟨?_, ?_, ?_⟩ <;> linarith

/-- Both sides of the low-difference split in the exceptional spectrum. -/
theorem lowDifferencePowers {h s k : ℚ} (hks : k ≤ h+s) :
    (h+k-s)/2+(7/64)*(h+s-k) ≤ h ∧
    (k ≤ h → k/2+(7/64)*(h+s-k) ≤ h/2+(7/64)*s) ∧
    (h ≤ k → h/2+(7/64)*(h+s-k) ≤ h/2+(7/64)*s) := by
  refine ⟨?_, ?_, ?_⟩
  · linarith
  · intro hk
    linarith
  · intro hk
    linarith

theorem levelAfterLowering {B d C : ℕ} (hB : 0 < B) :
    B ∣ d*C ↔ B / Nat.gcd B d ∣ C := by
  have hg : 0 < Nat.gcd B d := Nat.gcd_pos_of_pos_left d hB
  have hgb := Nat.gcd_dvd_left B d
  have hgd := Nat.gcd_dvd_right B d
  have hb : Nat.gcd B d * (B / Nat.gcd B d) = B := Nat.mul_div_cancel' hgb
  have hdd : Nat.gcd B d * (d / Nat.gcd B d) = d := Nat.mul_div_cancel' hgd
  have hcop := Nat.coprime_div_gcd_div_gcd (m := B) (n := d) hg
  constructor
  · intro h
    have h' : Nat.gcd B d * (B / Nat.gcd B d) ∣
        Nat.gcd B d * ((d / Nat.gcd B d) * C) := by
      simpa only [← Nat.mul_assoc, hb, hdd] using h
    exact hcop.dvd_of_dvd_mul_left ((Nat.dvd_of_mul_dvd_mul_left hg h'))
  · rintro ⟨k, hk⟩
    refine ⟨(d / Nat.gcd B d) * k, ?_⟩
    calc
      d*C = (Nat.gcd B d * (d / Nat.gcd B d)) * ((B / Nat.gcd B d) * k) := by
        rw [hdd, hk]
      _ = (Nat.gcd B d * (B / Nat.gcd B d)) * ((d / Nat.gcd B d) * k) := by ring
      _ = B * ((d / Nat.gcd B d) * k) := by rw [hb]

theorem smallerPrimeInCompact {s t ε : ℚ} (he : ε ≤ 1/1000)
    (hs : 7/32-ε < s) (hst : s ≤ t) (hw : s+t ≤ 481/1000) :
    1/8+1/125 ≤ s ∧ s ≤ 1/4-1/125 := by constructor <;> linarith

theorem otherPairInCompact {s ε : ℚ} (he : ε ≤ 1/1000)
    (hs₁ : 7/32-ε < s) (hs₂ : s < 7/32+2*ε) :
    1/8+1/125 ≤ s ∧ s ≤ 1/4-1/125 := by constructor <;> linarith

#print axioms relativeExponents
#print axioms fullWindowSpectral
#print axioms compactWindowSpectral
#print axioms diagonalMargins
#print axioms lowDifferencePowers
#print axioms levelAfterLowering
#print axioms smallerPrimeInCompact
#print axioms otherPairInCompact

end GoldbachCollab.FixedIndexEndpointPrimes
