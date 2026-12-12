import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace GoldbachCollab.AuxiliaryPrimeInSecondSquare

-- In note 278 (7), u=r/gcd(r,r'), v=r'/gcd(r,r').
-- B = g*l*u*v and z = u*v*s*t. The g*l factor cancels modulo c.
theorem mergedChange {c d g l u v s t y i j a b w : ℤ}
    (hd : d=g*l*u*v*y+c*a) (hi : d*s*t*i=1+c*b)
    (hj : y*u*v*s*t*j=1+c*w) :
    c ∣ g*l*i-j := by
  refine ⟨b*j-a*s*t*i*j-g*l*i*w, ?_⟩
  linear_combination j*hi - s*t*i*j*hd - g*l*i*hj

theorem frequencyIdentity (l u v s t h k : ℤ) :
    l*u*h*t-l*v*k*s=l*(u*h*t-v*k*s) := by ring

theorem scales {s d q m : ℚ} (hs : 199/1000 ≤ s) (hs' : s ≤ 201/1000)
    (hd : 348/1000 ≤ d) (hd' : d ≤ 401/1000)
    (hq : 537/1000 ≤ q) (hq' : q ≤ 543/1000) (hm : m+d+s=1) :
    4/1000 ≤ d+s-q ∧ d+s-q ≤ 65/1000 ∧
    84/1000 ≤ q-m ∧ q-m ≤ 145/1000 ∧ (d+s)/2-m ≤ -(97/1000) := by
  constructor
  · linarith
  constructor
  · linarith
  constructor
  · linarith
  constructor <;> linarith

theorem fifthOrder {x y z d : ℚ}
    (hx : 134/1000 < x) (hy : x ≤ y) (hz : y ≤ z) (ha : x+y+z+d ≤ 801/1000) :
    d < 399/1000 ∧ d < x+y+z := by constructor <;> linarith

theorem diagonal {d m s q g t : ℚ} (hd : d ≤ m)
    (hg : g+2/1000 ≤ d+s-q) (ht : 0 ≤ t) :
    g+(q-m)-s-t ≤ -(2/1000) := by linarith

theorem diagonalScale (g r t s d h : ℚ) :
    (g+r+t)+s+(d+s)+(d-g-r-t)+(h-t)-(2*d+3*s-g)=g+h-s-t := by ring

theorem lowFrequencies {s h f t : ℚ} (hs : 199/1000 ≤ s)
    (hs' : s ≤ 201/1000) (hh : 84/1000 ≤ h) (hh' : h ≤ 145/1000)
    (hf : f ≤ 65/1000) (ht : t ≤ 2/1000) :
    f+h/2 < s ∧ h+1/10000 < s ∧
    (7/32)*(h+t+s)-h ≤ -(7875/1000000) := by
  constructor
  · linarith
  constructor <;> linarith

theorem spectralScale (g r t s d h : ℚ) :
    r+t+2*s+(d+s-g-r)+h+(g+r+t+s)/2-(2*d+3*s-g)
      = h+t+(g+r+t+s)/2-d := by ring

theorem spectral {s d q m g t : ℚ}
    (hs : s ≤ 201/1000) (hd : d ≤ 401/1000) (hq : q ≤ 543/1000)
    (hm : m+d+s=1) (hg : g+2/1000 ≤ d+s-q) (ht : t ≤ 2/1000) :
    7/64+(q-m)+t+(g+2/1000+t+s)/2-d+
      (7/64)*(d+s-q-g-2/1000) ≤ -(13625/1000000) := by linarith

theorem costs : -(2:ℚ)/1000/2 + 2/10000 = -(8/10000) := by norm_num

end GoldbachCollab.AuxiliaryPrimeInSecondSquare

#print axioms GoldbachCollab.AuxiliaryPrimeInSecondSquare.mergedChange
#print axioms GoldbachCollab.AuxiliaryPrimeInSecondSquare.frequencyIdentity
#print axioms GoldbachCollab.AuxiliaryPrimeInSecondSquare.scales
#print axioms GoldbachCollab.AuxiliaryPrimeInSecondSquare.fifthOrder
#print axioms GoldbachCollab.AuxiliaryPrimeInSecondSquare.diagonal
#print axioms GoldbachCollab.AuxiliaryPrimeInSecondSquare.diagonalScale
#print axioms GoldbachCollab.AuxiliaryPrimeInSecondSquare.lowFrequencies
#print axioms GoldbachCollab.AuxiliaryPrimeInSecondSquare.spectralScale
#print axioms GoldbachCollab.AuxiliaryPrimeInSecondSquare.spectral
#print axioms GoldbachCollab.AuxiliaryPrimeInSecondSquare.costs
