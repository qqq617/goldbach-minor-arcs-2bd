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


theorem rcpc_gcd (u g r b a z : ℤ)
    (h : a*g+z*u=1) (h₁ : b ∣ g) (h₂ : b ∣ u*r) : b ∣ r := by
  obtain ⟨x,hx⟩ := h₁
  obtain ⟨y,hy⟩ := h₂
  exact ⟨a*x*r+z*y,by linear_combination -r*h + a*r*hx + z*hy⟩

theorem rcpc_residue (x c d A g l e m z : ℤ)
    (h : d*x=A*g+c*l) (hi : e*A+m*c=1)
    (h₁ : z ∣ x) (h₂ : z ∣ c) : z ∣ g := by
  obtain ⟨u,hu⟩ := h₁
  obtain ⟨v,hv⟩ := h₂
  exact ⟨e*d*u-e*l*v+m*g*v,by
    linear_combination -e*h-g*hi+e*d*hu+(m*g-e*l)*hv⟩

theorem rcpc_inclusion (x c d A g l e m z : ℤ)
    (h : d*x=A*g+c*l) (hi : e*d+m*c=1)
    (h₁ : z ∣ g) (h₂ : z ∣ c) : z ∣ x := by
  obtain ⟨u,hu⟩ := h₁
  obtain ⟨v,hv⟩ := h₂
  exact ⟨e*A*u+e*l*v+m*x*v,by
    linear_combination e*h-x*hi+e*A*hu+(m*x+e*l)*hv⟩

theorem rcpc_bucket (n r v h b t : ℝ)
    (hn : 0<n) (hr : 0<r) (hv : 0<v) (hb : 0<b) (ht : 0<t) :
    (n^2*(r*v)*r/(b*t))^3*t*((n*r*v)^2/b+b*v^3*h)*(v*h)^2 /
    (n^2*(r*v)^2)^4 =
    (h^2/(b^4*v)+h^3/(b^2*(n*r)^2))/t^2 := by field_simp

theorem rcpc_fixed (n r v h b : ℝ)
    (hn : 0<n) (hr : 0<r) (hv : 0<v) (hb : 0<b) :
    r^4*(n^2*(r*v)/b)^3*((n*r*v)^2/b+b*v^3*h)*(v*h)^2 /
    (n^2*(r*v)^2)^4 =
    r*(h^2/(b^4*v)+h^3/(b^2*(n*r)^2)) := by field_simp

theorem rcpc_exponents (n a w q h : ℝ) (he : h=n+a+w+q-1) :
    2*h-w=2*n+2*a+w+2*q-2 ∧
    3*h-2*(n+a)=n+a+3*w+3*q-3 := by
  constructor <;> linarith

theorem rcpc_bounds (n a w f q h : ℝ)
    (hf : f=n+a+w-q) (hh : h=n+a+w+q-1)
    (hp : 0<f) (hq : 529/1000≤q)
    (h₁ : 2*h<w) (h₂ : 3*h<2*(n+a)) (hs : n+a<2*w) :
    f<h ∧ h<w ∧ h<n+a ∧ n+a+w<3*w ∧ f<w := by
  refine ⟨?_,?_,?_,?_,?_⟩ <;> linarith

theorem rcpc_new (w n q h : ℝ) (hh : h=n+w+q-1)
    (hw : w ≤ 2958/10000) (hn : n ≤ 28705/100000)
    (hq : q ≤ 5625/10000) :
    2*h-w ≤ -(51:ℝ)/10000 ∧ 3*h-2*n ≤ -(13805:ℝ)/100000 := by
  constructor <;> linarith

end GoldbachCollab.MajorBridge
end
