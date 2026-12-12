import Mathlib.Data.Nat.ModEq
import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace GoldbachCollab.OnePrimeLevelAverage

-- Factor switch of the Kuznetsov modulus, including shared primes.
theorem sameModulus (s t l : ℕ) : s*t*l=s*l*t := by ring

theorem weightedLevelCondition {d s t u d₁ s₁ : ℕ}
    (hd : d=u*d₁) (hs : s=u*s₁) (hu : 0 < u) (hc : Nat.Coprime d₁ s₁) :
    d ∣ s*t ↔ d₁ ∣ t := by
  rw [hd,hs,mul_assoc,Nat.mul_dvd_mul_iff_left hu]
  exact ⟨fun h => hc.dvd_of_dvd_mul_left h,fun h => dvd_mul_of_dvd_right h s₁⟩

-- All remaining variables are exponents to base A.
theorem longDivisor {j t s d : ℚ} (hd : (j+t)/2-s ≤ d) :
    j+t-2*d ≤ 2*s := by linarith

theorem shortDivisor {j t s d : ℚ} (hd₀ : 0 ≤ d) (hd : d ≤ (j+t)/2-s) (hj : j ≤ s) (ht : t ≤ 2*s) :
    d ≤ s/2 ∧ s ≤ t-d := by constructor <;> linarith

theorem badIndex {s j t : ℚ} (hj : j ≤ s) (ht : t ≤ 2*s) :
    -s+(j+t-2*s) ≤ 0 := by linarith

theorem principalRemainder (s n z : ℚ) :
    n-s-(n-2*s-z)=s+z := by ring

theorem repeatedLevel {s x y : ℚ} (hx : x ≤ s) (hy : y ≤ 2*s) :
    x+y-2*s ≤ s := by linarith

theorem heightCost (z v : ℚ) :
    -z+2*v+(2*v-z) = 2*(2*v-z) ∧ -z+2*v-(2*v-z) = 0 := by
  constructor <;> ring

theorem layerAlgebra (s j t d r : ℚ) :
    let x := j-d
    let y := t-d
    x+y-2*s+s/4+(s-x)-s = s/4+t-d-2*s ∧
    x+y-2*s+s/4+(s-x)+(s+r-y)-s = s/4+r-s := by
  dsimp only
  constructor <;> ring

theorem smallExtra {s r : ℚ} (hs : 0 ≤ s) (hr : r ≤ 3/5*s) :
    s/4+r-s ≤ 0 := by linarith

end GoldbachCollab.OnePrimeLevelAverage

#print axioms GoldbachCollab.OnePrimeLevelAverage.sameModulus
#print axioms GoldbachCollab.OnePrimeLevelAverage.weightedLevelCondition
#print axioms GoldbachCollab.OnePrimeLevelAverage.longDivisor
#print axioms GoldbachCollab.OnePrimeLevelAverage.shortDivisor
#print axioms GoldbachCollab.OnePrimeLevelAverage.badIndex
#print axioms GoldbachCollab.OnePrimeLevelAverage.principalRemainder
#print axioms GoldbachCollab.OnePrimeLevelAverage.repeatedLevel
#print axioms GoldbachCollab.OnePrimeLevelAverage.heightCost
#print axioms GoldbachCollab.OnePrimeLevelAverage.layerAlgebra
#print axioms GoldbachCollab.OnePrimeLevelAverage.smallExtra
