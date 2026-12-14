import Mathlib.Analysis.Real.Sqrt
import Mathlib.Data.Int.ModEq
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

noncomputable section
open Finset
namespace GoldbachCollab.MajorBridge


theorem reducedCrossTerm (Q x i k u r m j : ℤ)
    (hi : Q*i-x=r*m) (hu : Q*u-1=r*j) :
    k*i-k*x*u=r*(k*m*u-k*i*j) := by
  linear_combination k*u*hi-k*i*hu

theorem reducedFirstNeighbor (d x g r t : ℤ)
    (ht : d*x-g=r*t) :
    x*d-t*r=g := by linear_combination ht

theorem reducedSecondUnit (d x g r t a b : ℤ)
    (ht : d*x-g=r*t) (hu : a*g+b*d=1) :
    (-a*r)*t+(a*x+b)*d=1 := by
  linear_combination hu+a*ht

theorem reducedDetDivisor (r p x y n u v b : ℤ)
    (hr : r=b*u) (hp : p=b*v) :
    x*p-y*r-n*r*p=b*(x*v-y*u-n*u*p) := by
  linear_combination x*hp-(y+n*p)*hr

theorem reducedPrimitivePosition (C N Z G : ℝ)
    (hc : 0 < C) (hn : 0 < N) (hg : 0 < G)
    (hz : Z=C*N/G) : Z/(C*N)=1/G := by
  rw [hz]
  field_simp

theorem reducedSizeBound (U Z r p b : ℝ)
    (hz : 0 < Z) (hr : 0 < r) (hp : 0 < p) (hb : 0 < b) :
    Z/(r*p)*(2*(U*r*p/(Z*b))*b)=2*U := by
  field_simp

theorem reducedDiagonalLevel (N S F G K H : ℝ)
    (hn : 0 < N) (hs : 0 < S) (hf : 0 < F) :
    G^2/(F*N^2*S^3)*((N*S*N*K)*S*H)=K*G^2*H/(F*S) := by
  field_simp

theorem reducedWiderSide (z s f h : ℝ)
    (hz : 0.28995 ≤ z) (hs : 0.29989 ≤ s)
    (hf : f ≤ 0.027835) (hh : h ≤ 0.152735) :
    0.118 + f < s ∧ 0.118+f+h-s ≤ -0.00132 ∧
    0.118+f+2*h-z-s ≤ -0.138535 := by
  constructor
  · linarith
  · constructor <;> linarith

end GoldbachCollab.MajorBridge
end
