import Mathlib.Analysis.Real.Sqrt
import Mathlib.Data.Int.ModEq
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

noncomputable section
open Finset
namespace GoldbachCollab.MajorBridge


/-! Local assertions for the common residue label and the change of variables in 409. -/

theorem common_lift_unique (A m l x y b b' z z' : ℤ)
    (hi : m*x+l*y = 1) (h : m*b = A+l*z) (h' : m*b' = A+l*z') :
    l ∣ b-b' := by
  refine ⟨(z-z')*x+(b-b')*y, ?_⟩
  linear_combination x*h-x*h'-(b-b')*hi

theorem common_lift_same_prime (A l p U V x y t z : ℤ)
    (hi : x*A+y*p = 1) (hd : U-V = l*t)
    (hm : A*(U-V) = l*p*z) :
    l*p ∣ U-V := by
  refine ⟨x*z+y*t, ?_⟩
  linear_combination x*hm+y*p*hd-(U-V)*hi

theorem common_lift_two_centers (L T h f g w z : ℝ)
    (hl : 0 < L) (hf : 0 < f) (hg : 0 < g) (hw : 0 < w)
    (hh : z*h = T) (he : f*g = w*T) :
    z*h/(L*f*g) = 1/(L*w) := by
  apply (div_eq_div_iff (by positivity) (by positivity)).mpr
  linear_combination L*w*hh - L*he

theorem common_lift_mixed_new (l p q f t : ℝ)
    (hl : 0 < l) (hp : 0 < p) (hq : 0 < q) (hf : 0 < f)
    (ht : 0 < t) (he : t = f*(q-1)) :
    (q-1)/(l*p*q*t) = 1/(l*p*q*f) := by
  apply (div_eq_div_iff (by positivity) (by positivity)).mpr
  linear_combination -l*p*q*he

theorem common_lift_hit (A c₀ d₀ s u v Y L l r m : ℤ) (hl : l ≠ 0)
    (hc : c₀-d₀*s = l*r) (h₁ : A-c₀*m = l*u*Y) (h₂ : A-d₀*s*m = l*v*L) :
    d₀*u*s*Y+A*r = c₀*v*L := by
  apply mul_left_cancel₀ hl
  linear_combination c₀*h₂-d₀*s*h₁-A*hc

theorem common_lift_recover (A c₀ d₀ s u v Y L l r x y : ℤ) (hc₀ : c₀ ≠ 0)
    (hi : r*x+c₀*y = 1) (hc : c₀-d₀*s = l*r)
    (he : d₀*u*s*Y+A*r = c₀*v*L) :
    ∃ m : ℤ, A-c₀*m = l*u*Y ∧ A-d₀*s*m = l*v*L := by
  have hd : c₀ ∣ A-l*u*Y := by
    refine ⟨x*(v*L-u*Y)+y*(A-l*u*Y), ?_⟩
    linear_combination x*he+x*u*Y*hc-(A-l*u*Y)*hi
  obtain ⟨m, hm⟩ := hd
  refine ⟨m, by linear_combination hm, ?_⟩
  apply mul_left_cancel₀ hc₀
  linear_combination A*hc+d₀*s*hm+l*he

theorem common_lift_norm (X D R S A N B : ℝ) (hn : D*S = N)
    (hx : X*(B*R) = A) : B*(X*(D*R)*S) = A*N := by
  linear_combination D*S*hx+A*hn

theorem common_lift_ranges (x y z w p e g f h : ℝ)
    (hx : 0.22999 ≤ x) (hxy : x ≤ y) (hyz : y ≤ z) (hz : z ≤ 0.23001)
    (hs : x+y+z+w = 1) (hp : 0.49999 ≤ p) (hp' : p ≤ 0.5)
    (he : 0.06249 ≤ e) (he' : e ≤ 0.0625)
    (hg : 0 ≤ g) (hg' : g ≤ 0.006)
    (hf : f = x+w-p-g) (hh : h = 2*(p+e)+f-1) :
    0.03398 ≤ f ∧ f ≤ 0.04003 ∧ 0.05649 ≤ e-g ∧ f < e-g ∧
    1.5*(p+e+f)-1 < -0.096 ∧ h+f-x < -0.0249 ∧
    p+e+f-h = 1-p-e := by
  repeat' apply And.intro
  all_goals linarith

end GoldbachCollab.MajorBridge
end
