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


theorem fejerTriangle (n : ℝ) :
    n+2*((n-1)*n/2)=n^2 := by ring

theorem fejerUnitImage (q j u k t A b : ℤ)
    (h : A*q=j+u*k) (g : q*t=1+u*b) :
    A-j*t=u*(k*t-A*b) := by linear_combination t*h-A*g

theorem fejerUnitShift (a u j X Y : ℤ) (h : X=Y+u*j) :
    a*X=a*Y+u*(a*j) := by linear_combination a*h

theorem fejerMultiplePhase (r u a b k Q v w : ℤ)
    (h : k=r*v) (g : Q*w=1+u*r*b) :
    k*w*a*Q-r*v*a=u*r^2*b*v*a := by
  linear_combination w*a*Q*h+r*v*a*g

theorem fejerCrtQuotient (h x r y b : ℤ) (g : h=r*y) :
    h*x-r*b=r*(y*x-b) := by linear_combination x*g

theorem fejerPairArgument (z s q : ℝ) :
    1+(z+s-q)+(2*s+(z+s+q-1))-4*s-2*z=0 := by ring

theorem fejerScale (A C F H S N : ℝ) (hc : C^2=A*F*H)
    (he : C=N*S) : A*F*(S^2*H)=N^2*S^4 := by
  rw [he] at hc
  linear_combination -S^2*hc

theorem fejerSmallHeight (s h : ℝ)
    (hs : 29989/100000 ≤ s) (hh : h ≤ 152735/1000000) :
    2*s+h < 4*s := by linarith

theorem fejerRemoveLowMargin (z q : ℝ)
    (hz : 28995/100000 ≤ z) (hq : q ≤ 5625/10000) :
    q-2*z+119/10000+54/10000 ≤ -(1/10000) := by linarith

end GoldbachCollab.MajorBridge
end
