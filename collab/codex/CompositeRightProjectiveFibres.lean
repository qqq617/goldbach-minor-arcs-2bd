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


theorem crpf_cross (a g d j G D J c x u v : ℤ)
    (h : x*d*j=a*g+c*u) (k : x*D*J=a*G+c*v) :
    a*(g*D*J-G*d*j)=c*(v*d*j-u*D*J) := by
  linear_combination d*j*k - D*J*h

theorem crpf_cancel (b g d j G D J : ℤ)
    (hb : 0 < b) (h : (b*g)*D*(b*J)=(b*G)*d*(b*j)) :
    g*(D*J)=G*(d*j) := by
  apply mul_left_cancel₀ (pow_ne_zero 2 hb.ne')
  linear_combination h

theorem crpf_tensor (g d j x y u v : ℤ)
    (h : x*g+y*d=1) (k : u*g+v*j=1) :
    (x*u*g+x*v*j+y*u*d)*g+y*v*(d*j)=1 := by
  linear_combination (u*g+v*j)*h+k

theorem crpf_denominator (g G e E x y : ℤ)
    (h : x*g+y*e=1) (k : g*E=G*e) :
    e ∣ E := ⟨x*G+y*E,by linear_combination -E*h+x*k⟩

theorem crpf_bucket (a b w : ℝ) (hb : 0 < b) :
    (a/b)^3*(b*w)=a^3*w/b^2 := by field_simp

theorem crpf_amplification (n j v h : ℝ) (hn : 0<n) (hj : 0<j) (hv : 0<v) :
    (n^2*(j*v)*j)^3*(n*(j*v))^2*(v*h)^2*(1+v^2/(n*(j*v))) /
      (n^2*(j*v)^2)^4 = h^2/v+h^2/(n*j) := by field_simp

theorem crpf_independent (n j v h : ℝ) (hn : 0<n) (hj : 0<j) (hv : 0<v) :
    (n^2*(j*v))^3*j^4*(n*(j*v))^2*(v*h)^2*(1+v^2/(n*(j*v))) /
      (n^2*(j*v)^2)^4 = j*(h^2/v+h^2/(n*j)) := by field_simp

theorem crpf_parameters (n a v q h f : ℝ)
    (hq : 529/1000 ≤ q)
    (hf : f=n+a+v-q) (hh : h=n+a+v+q-1)
    (hp : 0<f) (hv : 2*h<v) (hn : 2*h<n+a) (hc : n+a<2*v) :
    0<h ∧ f<v ∧ v+h<n+a+v ∧ n+a+v<3*v ∧ h<v := by
  refine ⟨?_,?_,?_,?_,?_⟩ <;> linarith

end GoldbachCollab.MajorBridge
end
