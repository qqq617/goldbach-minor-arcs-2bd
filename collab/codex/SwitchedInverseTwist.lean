import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace GoldbachCollab.SwitchedInverseTwist

-- Local coefficient identity (7), after multiplication by x-y.
-- In shifted, u=x^(alpha-1), v=y^(alpha-1), alpha >= 1.
theorem unshifted (x y lam e : ℚ) :
    x*(1-lam*y+e*y^2)-y*(1-lam*x+e*x^2) = (x-y)*(1-e*x*y) := by ring

theorem shifted (x y u v lam e : ℚ) :
    x^2*u*(1-lam*y+e*y^2)-y^2*v*(1-lam*x+e*x^2) =
      x^2*u-y^2*v-lam*x*y*(x*u-y*v)+e*x^2*y^2*(u-v) := by ring

-- Both ratios in the collision estimate have the same determinant.
theorem reciprocalCross {a b r t s i j z h l : ℤ}
    (hr : r*i=1+s*h) (ht : t*j=1+s*l) (hz : a*i-b*j=s*z) :
    a*t-b*r=s*(r*t*z-a*t*h+b*r*l) := by
  linear_combination r*t*hz - a*t*hr + b*r*ht

-- The following variables are exponents to base A.
theorem scaling {b d k k₂ d₀ : ℚ}
    (hb : b=d+k+2*k₂) (hk : 0 ≤ k) (hk' : 0 ≤ k₂) :
    d+(7/32)*k-d₀-b ≤ -d₀ := by linarith

theorem directLength (s x y z v d₀ b₁ b₂ u : ℚ) :
    let c := x+y-s-z-d₀
    let i := x-b₁-u
    let t := y-b₂-u
    i+t-c-2*v = s+d₀-(2*v-z)-(b₁+b₂)-2*u := by
  dsimp only
  ring

theorem dualLengths (s x y z v d₀ b₁ b₂ u k : ℚ) :
    let c := x+y-s-z-d₀
    let i := c+2*v-(x-b₁-u)
    let t := c+s+k+2*v-(y-b₂-u)
    i+t-c-2*v = 2*v-z+b₁+b₂+2*u-(d₀-k) ∧
    s-t = d₀-k+s-x-b₂-u-(2*v-z) := by
  dsimp only
  constructor <;> ring

theorem directLarge {s u r y : ℚ}
    (hs : 0 ≤ s) (hu : s/4 ≤ u) (hr : s/4 ≤ r) (hr' : r ≤ (3/5)*s) :
    s-3*u ≤ s/4 ∧ s-y-2*u ≤ s/4+(r-y) ∧
    r-2*u ≤ s/10 ∧ r-y-u ≤ r-y := by
  repeat' first | constructor | linarith

theorem switchSmall {s u r : ℚ} (hs : 0 ≤ s) (hu : u ≤ s/4) (hr : r ≤ (3/5)*s) :
    u+r-s ≤ -(3/20)*s ∧ (7/32)*s ≤ s/4 := by
  constructor <;> linarith

theorem dualCoefficients {d d₀ k b₂ ds : ℚ}
    (hd : d ≤ d₀) (hk : 0 ≤ k) (hk' : k ≤ ds) (hb : k ≤ b₂) :
    d+(7/32)*k-d₀-ds ≤ 0 ∧ d+(7/32)*k-d₀-b₂ ≤ 0 := by
  constructor <;> linarith

theorem smallBlock {s m t : ℚ} (ht : 0 ≤ t) :
    -(7/32)*(t-m)+s-m ≤ (7/32)*s+(1-7/32)*(s-m) := by linarith

theorem trivialTwist {s r u d₀ : ℚ}
    (hs : 0 ≤ s) (hr : r ≤ (3/5)*s) (hu : u ≤ s/4) (hd : s ≤ d₀) :
    r-d₀ ≤ 0 ∧ r+2*u-s-(1-7/32)*d₀ ≤ 0 := by
  constructor <;> linarith

theorem crossover {s u : ℚ} :
    (s/4 ≤ u ∧ s-3*u ≤ s/4) ∨ u ≤ s/4 := by
  rcases le_total u (s/4) with h | h
  · exact Or.inr h
  · exact Or.inl ⟨h,by linarith⟩

end GoldbachCollab.SwitchedInverseTwist

#print axioms GoldbachCollab.SwitchedInverseTwist.unshifted
#print axioms GoldbachCollab.SwitchedInverseTwist.shifted
#print axioms GoldbachCollab.SwitchedInverseTwist.reciprocalCross
#print axioms GoldbachCollab.SwitchedInverseTwist.scaling
#print axioms GoldbachCollab.SwitchedInverseTwist.directLength
#print axioms GoldbachCollab.SwitchedInverseTwist.dualLengths
#print axioms GoldbachCollab.SwitchedInverseTwist.directLarge
#print axioms GoldbachCollab.SwitchedInverseTwist.switchSmall
#print axioms GoldbachCollab.SwitchedInverseTwist.dualCoefficients
#print axioms GoldbachCollab.SwitchedInverseTwist.smallBlock
#print axioms GoldbachCollab.SwitchedInverseTwist.trivialTwist
#print axioms GoldbachCollab.SwitchedInverseTwist.crossover
