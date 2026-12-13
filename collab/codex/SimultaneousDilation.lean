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

/- Algebraic components of the dilation in 434. -/

theorem simd_true (l p A m U a : ℤ) (ha : a ≠ 0) :
    a*l*p ∣ a*A-(a*m)*U ↔ l*p ∣ A-m*U := by
  rw [mul_assoc, mul_assoc a m, ← mul_sub]
  exact mul_dvd_mul_iff_left ha

theorem simd_lift (l A m i a : ℤ) (ha : a ≠ 0) :
    a*l ∣ a*A-a*m*i ↔ l ∣ A-m*i := by
  rw [mul_assoc a m, ← mul_sub]
  exact mul_dvd_mul_iff_left ha

theorem simd_project (r N M T : ℝ) (hr : 0 < r) (hn : 0 < N)
    (he : M=r*N) : r*(T/M)=T/N := by
  rw [he]
  field_simp

theorem simd_average (A B X Y : ℝ) :
    A*B-A*Y-X*B+X*Y=(A-X)*(B-Y) := by ring

theorem simd_pair (m a A k g u i X Y : ℤ)
    (hx : m*X=a*A*(1+k*g*u*i)) (hy : X-Y=k*g) :
    m*X-a*A=a*A*k*g*u*i ∧
    (m*Y-a*A)*X=a*A*k*g*(Y*u*i-1) := by
  constructor
  · linear_combination hx
  · linear_combination Y*hx - a*A*hy

theorem simd_phase (a m A k g u v i X h : ℤ) (he : m*X=a*A*(1+k*g*u*i)) :
    h*m*(X*v) = a*A*h*v + (k*u*v)*(A*g*(a*h)*i) := by
  linear_combination h*v*he

theorem simd_period (k p m A U j d : ℤ) (he : m*U-A=k*d)
    (hk : k ≠ 0) :
    k*p ∣ (m+k*j)*U-A ↔ p ∣ d+j*U := by
  have h : (m+k*j)*U-A=k*(d+j*U) := by linear_combination he
  rw [h]
  exact mul_dvd_mul_iff_left hk

theorem simd_scale (N B M R P : ℝ) (hB : 0 < B) (hM : 0 < M)
    (hp : 0 < P) (hr : 0 < R) :
    (N*R)^2/(B*R^2/M) = M*N^2/B ∧
    (P*B)*R^2/(P*M) = B*R^2/M ∧
    (N/(P*B))^2*(P*(B*R^2/M)) = (N/B)^2*(B*R^2/M)/P := by
  refine ⟨?_,?_,?_⟩ <;> field_simp

theorem simd_margin (x y z p h g : ℝ)
    (hx : 22999/100000 ≤ x) (hy : x ≤ y) (hz : y ≤ z)
    (hz' : z ≤ 23001/100000) (hp : 49999/100000 ≤ p) (hp' : p ≤ 1/2)
    (hh : h ≤ 625/10000) (hg : 0 ≤ g) (hg' : g ≤ 51/10000) :
    let f := 1-y-z-p-g
    32/1000-f ≤ -28/10000 ∧
    3*f+2*(p+h)-1-x-16/1000 ≤ -9/10000 ∧
    16/1000+34/1000-x+(p+h)-(y+z) ≤ -7/100 ∧
    h-g+(1-y-z)/2-(y+z) ≤ -12/100 := by
  dsimp
  refine ⟨?_,?_,?_,?_⟩ <;> linarith

end GoldbachCollab.MajorBridge
end
