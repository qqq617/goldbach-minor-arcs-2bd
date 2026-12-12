import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace GoldbachCollab.BalancedThreePrimes

-- Verification of (5) before multiplying by the shift A.
-- i is an inverse of u*r₁ modulo c*r₂, c-u = l*δ*f.
theorem crtInverse {c u r₁ r₂ j f i w : ℤ}
    (hu : c-u=j*f) (hi : u*r₁*i=1+c*r₂*w) :
    c*(r₁*i-r₂*w)=1+j*f*r₁*i ∧ u*(r₁*i-r₂*w)=1+j*r₂*(f*w) := by
  constructor
  · linear_combination r₁*i*hu + hi
  · linear_combination r₂*w*hu + hi

-- All other variables are logarithms to base A.
theorem independentWindow {x y z : ℚ}
    (hx : 4/15-1/1000 ≤ x) (hz : z ≤ 4/15+1/1000)
    (hxy : x ≤ y) :
    134/1000 < x ∧ z < 283/1000 ∧ 2*z < x+y+z := by
  constructor
  · linarith
  constructor <;> linarith

theorem threePrimes {x y z : ℚ} (hxy : x ≤ y) (hyz : y ≤ z)
    (hz : z ≤ 283/1000) (hl : 799/1000 ≤ x+y+z) (hu : x+y+z ≤ 801/1000) :
    516/1000 ≤ x+y ∧ x+y ≤ 534/1000 ∧
    x+y-283/1000 ≤ x ∧ x ≤ (x+y)/2 ∧
    233/1000 ≤ x ∧ x ≤ 267/1000 ∧ 258/1000 ≤ y ∧ y ≤ 283/1000 := by
  repeat' first | constructor | linarith

theorem dispersionScales {n p e : ℚ}
    (hn : 516/1000 ≤ n) (hn' : n ≤ 534/1000)
    (hp : 479/1000 ≤ p) (hp' : p ≤ 481/1000)
    (he : 59/1000 ≤ e) (he' : e ≤ 61/1000) :
    35/1000 ≤ n-p ∧ n-p ≤ 55/1000 ∧
    113/1000 ≤ p+2*e+n-1 ∧ p+2*e+n-1 ≤ 137/1000 ∧
    466/1000 ≤ 1-n ∧ 1-n ≤ 484/1000 ∧
    e+(n+e)/2-(1-n) ≤ -(1075/10000) := by
  repeat' first | constructor | linarith

theorem diagonal {n x p e : ℚ}
    (hx : n-283/1000 ≤ x) (hn : n ≤ 534/1000)
    (hp : 479/1000 ≤ p) (he : e ≤ 61/1000) :
    2*(n-p)+(p+2*e+n-1)-x ≤ -(6/1000) := by linarith

theorem coefficientEndpoint {h x f : ℚ}
    (hh : 113/1000 ≤ h) (hh' : h ≤ 137/1000)
    (hx : 233/1000 ≤ x) (hx' : x ≤ 267/1000) (hf : f ≤ 55/1000) :
    f+h < x ∧ (7/32)*(h+x)-h ≤ -(24625/1000000) := by
  constructor <;> linarith

theorem equalPrime {n x p h : ℚ} (hx : n-283/1000 ≤ x)
    (hp : 479/1000 ≤ p) (hh : h ≤ 137/1000) :
    7/64+(n-p)+h/2-x ≤ -(18125/1000000) := by linarith

theorem zeroFrequency {f h n e : ℚ} (hf : f ≤ 55/1000)
    (hh : h ≤ 137/1000) (hn : 516/1000 ≤ n) (he : 59/1000 ≤ e) :
    f+2*h-(n+e) ≤ -(246/1000) := by linarith

theorem normalizations (x y p e g : ℚ) :
    let n := x+y
    let h := p+2*e+n-1
    let f := n-p
    let target := 2*(y+e)+3*x-g
    (g+(n+e)+(y+e))+target=4*(n+e) ∧
    2*x+(n+e)+x/2+h-target = g+h+x/2-y-e ∧
    f+h+x/2-y-e = -1+e+n+3*x/2 := by
  dsimp only
  constructor
  · ring
  constructor <;> ring

theorem spectralEndpoint {n x e p : ℚ}
    (hn : n ≤ 534/1000) (hx : x ≤ 267/1000)
    (he : e ≤ 61/1000) (hp : 479/1000 ≤ p) :
    -1+e+n+3*x/2 ≤ -(45/10000) ∧
    -1+e+n+3*x/2+(1/4+(n-p)/4-x) ≤ -(775/100000) ∧
    -1+e+n+3*x/2+max 0 (1/4+(n-p)/4-x) ≤ -(45/10000) := by
  constructor
  · linarith
  constructor
  · linarith
  rcases le_total (0:ℚ) (1/4+(n-p)/4-x) with h | h
  · rw [max_eq_right h]
    linarith
  · rw [max_eq_left h]
    linarith

theorem rangeForLevelAverage {x h : ℚ}
    (hx : 233/1000 ≤ x) (hx' : x ≤ 267/1000)
    (hh : 113/1000 ≤ h) (hh' : h ≤ 137/1000) :
    x/3 ≤ x-h ∧ x-h ≤ (3/5)*x := by constructor <;> linarith

theorem fourBranches {n x e p : ℚ}
    (hn : n ≤ 534/1000) (hx : x ≤ 267/1000)
    (he : e ≤ 61/1000) (hp : 479/1000 ≤ p) :
    let a := -1+e+n+3*x/2
    let b := 1/4+(n-p)/4-x
    let c := (x/4+(25/32)*(1-2*p-2*e))/2
    a ≤ -(45/10000) ∧ a+b ≤ -(775/100000) ∧
    a+c ≤ -(2375/1000000) ∧ a+b+c ≤ -(5625/1000000) ∧
    a+max 0 b+max 0 c ≤ -(2375/1000000) := by
  dsimp only
  refine ⟨by linarith, by linarith, by linarith, by linarith, ?_⟩
  rcases le_total (0:ℚ) (1/4+(n-p)/4-x) with h | h
  · rw [max_eq_right h]
    rcases le_total (0:ℚ) ((x/4+(25/32)*(1-2*p-2*e))/2) with r | r
    · rw [max_eq_right r]
      linarith
    · rw [max_eq_left r]
      linarith
  · rw [max_eq_left h]
    rcases le_total (0:ℚ) ((x/4+(25/32)*(1-2*p-2*e))/2) with r | r
    · rw [max_eq_right r]
      linarith
    · rw [max_eq_left r]
      linarith

theorem tiedRatio (p e n : ℚ) :
    (n-p)-(p+2*e+n-1) = 1-2*p-2*e := by ring

theorem unsolvedBands {x y z : ℚ}
    (hx : 134/1000 < x) (hy : 256/1000 < y) (hz : 316/1000 < z)
    (hu : x+y+z < 801/1000)
    (h₁ : y+z < 586/1000 ∨ 590/1000 < y+z)
    (h₂ : y+z < 606/1000 ∨ 652/1000 < y+z) :
    (572/1000 < y+z ∧ y+z < 586/1000) ∨
    (590/1000 < y+z ∧ y+z < 606/1000) ∨
    (652/1000 < y+z ∧ y+z < 667/1000) := by
  rcases h₁ with h | h
  · exact Or.inl ⟨by linarith, h⟩
  rcases h₂ with h' | h'
  · exact Or.inr (Or.inl ⟨h, h'⟩)
  · exact Or.inr (Or.inr ⟨h', by linarith⟩)

end GoldbachCollab.BalancedThreePrimes

#print axioms GoldbachCollab.BalancedThreePrimes.crtInverse
#print axioms GoldbachCollab.BalancedThreePrimes.independentWindow
#print axioms GoldbachCollab.BalancedThreePrimes.threePrimes
#print axioms GoldbachCollab.BalancedThreePrimes.dispersionScales
#print axioms GoldbachCollab.BalancedThreePrimes.diagonal
#print axioms GoldbachCollab.BalancedThreePrimes.coefficientEndpoint
#print axioms GoldbachCollab.BalancedThreePrimes.equalPrime
#print axioms GoldbachCollab.BalancedThreePrimes.zeroFrequency
#print axioms GoldbachCollab.BalancedThreePrimes.normalizations
#print axioms GoldbachCollab.BalancedThreePrimes.spectralEndpoint
#print axioms GoldbachCollab.BalancedThreePrimes.rangeForLevelAverage
#print axioms GoldbachCollab.BalancedThreePrimes.fourBranches
#print axioms GoldbachCollab.BalancedThreePrimes.tiedRatio
#print axioms GoldbachCollab.BalancedThreePrimes.unsolvedBands
