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


theorem twoDilationFirstClear (a b l u j k : ℤ)
    (h : a*l=-1+u*j) (g : b*l=-1+u*k) :
    (a-b)*l = u*(j-k) := by linear_combination h-g

theorem twoDilationSecondClear (v w g h l m u : ℤ) :
    v*g*(u-m*h)-w*h*(u-l*g) =
    u*(v*g-w*h)+g*h*(w*l-v*m) := by ring

theorem twoDilationExactAtFirst (v w g h l m u : ℤ)
    (he : v*g*(u-m*h)=w*h*(u-l*g)) :
    g*h*(v*m-w*l)=u*(v*g-w*h) := by linear_combination -he

theorem twoDilationRatioClass (p q v w l m u i j : ℤ)
    (h : p*m-q*l=u*i) (g : v*m-w*l=u*j) :
    m*(p*w-q*v) = u*(i*w-j*q) := by
  linear_combination w*h-q*g

theorem twoDilationExactSameSlope (u g h l m : ℤ)
    (he : g*(u-m*h)=h*(u-l*g)) :
    u*(g-h)=g*h*(m-l) := by linear_combination he

theorem twoDilationWeight (x y : ℝ) :
    2*x^2*y^2 ≤ x^4+y^4 := by nlinarith [sq_nonneg (x^2-y^2)]

theorem twoDilationSecondScale (N S R B : ℝ) :
    S*N*(N*R+B) = N^2*S*R+N*S*B := by ring

theorem twoDilationFirstScale (P F S R : ℝ) (h : S ≠ 0) :
    (P*F)*P*F^2*R = (P*F)^2*S*(F/S)*R := by field_simp

theorem twoDilationNoIdentityScale (N S R : ℝ) (h : S ≠ 0) :
    N^2*R^2 = N^2*S*(R^2/S) := by field_simp

end GoldbachCollab.MajorBridge
end
