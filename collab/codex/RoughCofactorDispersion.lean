import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Data.Nat.GCD.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace GoldbachCollab.RoughCofactorDispersion

/-- The common step of two reduced slopes, allowing repeated factors
    between their numerators and between their denominators. -/
theorem crossGcd (f g x y : ℕ) (hx : Nat.Coprime f x) (hy : Nat.Coprime g y) :
    Nat.gcd (f*y) (g*x) = Nat.gcd f g * Nat.gcd y x := by
  apply Nat.dvd_antisymm
  · have h := Nat.gcd_mul_right_dvd_mul_gcd (f*y) g x
    rwa [hy.symm.gcd_mul_right_cancel f, hx.gcd_mul_left_cancel y] at h
  · exact Nat.dvd_gcd
      (Nat.mul_dvd_mul (Nat.gcd_dvd_left f g) (Nat.gcd_dvd_left y x))
      (Nat.mul_dvd_mul (Nat.gcd_dvd_right f g) (Nat.gcd_dvd_right y x))

theorem conductorGcd (f x q : ℕ) (hx : Nat.Coprime x q) :
    Nat.gcd (f*x) q = Nat.gcd f q := hx.gcd_mul_right_cancel f

/-- Exponents before and after dividing the squared spectral bound
    by the target for each grouping. The extra factor 1+EP is separate. -/
theorem normalizedPowers (ρ n p θ : ℚ) :
    let e := 2*ρ-1
    let h := e+n+2*p
    θ+2*ρ+8*n+8*p+2*h+2*(2*n+2*p)-2*(4*n+2*ρ+4*p) =
        -1+θ+e+6*n+8*p ∧
    θ+2*ρ+8*n+5*p+2*h+2*(2*n+p)-2*(4*n+2*ρ+3*p) =
        -1+θ+e+6*n+5*p := by
  dsimp
  constructor <;> ring

theorem conductorPowers (e n p θ : ℚ) :
    e+θ*(e+4*n+4*p)-(e+n+2*p) = θ*e+(4*θ-1)*n+(4*θ-2)*p ∧
    e+θ*(e+4*n+3*p)-(e+n+2*p) = θ*e+(4*θ-1)*n+(3*θ-2)*p := by
  constructor <;> ring

theorem symmetricMargin {n p : ℚ} (hn : n ≤ 5/108) (hp : p ≤ 1/16) :
    -1+7/32+6*n+8*p ≤ -(1/288) := by linarith

theorem asymmetricMargin {n p : ℚ} (hn : n ≤ 1/15) (hp : p ≤ 1/16) :
    -1+7/32+6*n+6*p ≤ -(1/160) := by linarith

theorem lowerWindowMargins {e n p : ℚ} (he : e ≤ -(1/16))
    (hn : n ≤ 1/12) (hp : p ≤ 1/16) :
    -1+7/32+6*n+5*p+e ≤ -(1/32) ∧
    -1+7/32+(7/32)*e+(5+4*(7/32))*n+(3+3*(7/32))*p < -(1/32) := by
  constructor <;> linarith

theorem movingPrefixAndFactorCount :
    (0 : ℚ) < 1+5/108-2*(49/100)-1/16 ∧
    (1/4 : ℚ) < 4*(5/108)+1/15 ∧ (1/4 : ℚ) < 6*(5/108) ∧
    (1/4 : ℚ) < 4*(1/15) ∧ (1/4 : ℚ) = 3*(1/12) := by norm_num

#print axioms crossGcd
#print axioms conductorGcd
#print axioms normalizedPowers
#print axioms conductorPowers
#print axioms symmetricMargin
#print axioms asymmetricMargin
#print axioms lowerWindowMargins
#print axioms movingPrefixAndFactorCount

end GoldbachCollab.RoughCofactorDispersion
