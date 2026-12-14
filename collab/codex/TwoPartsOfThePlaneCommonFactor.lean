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

theorem smoothPlaneFirst (A b u l X k m : ℤ)
    (h : b*u-l*X=A) (hu : k ∣ u) (hx : k ∣ X) :
    k ∣ m*A := by
  rw [← h]
  exact dvd_mul_of_dvd_right
    (dvd_sub (dvd_mul_of_dvd_right hu b) (dvd_mul_of_dvd_right hx l)) m

theorem smoothPlaneSecond (r n g b X e : ℤ)
    (h : X=r*n+g*b) (hr : e ∣ r) :
    e ∣ X ↔ e ∣ g*b := by
  rw [h]
  exact dvd_add_right (dvd_mul_of_dvd_left hr n)

theorem smoothPlaneUnique (k d y n a c x A G T : ℤ)
    (h : d*(k*x)-(k*c)*n=A*G) (h' : a*(k*x)-(k*c)*y=A*T) :
    k*c*(d*y-a*n)=A*(a*G-d*T) ∧
    k*x*(d*y-a*n)=A*(y*G-n*T) := by
  constructor
  · linear_combination a*h-d*h'
  · linear_combination y*h-n*h'

theorem smoothPlaneCauchy (N P S V F H : ℝ)
    (hf : F*P=N) :
    (N*P*S*V*F)*((N*S)^2*V*(S*H)^2)*S =
        (N*P*S*V*F*S^2)^2 * H^2 := by
  linear_combination -(N^2*P*S^6*V^2*F*H^2)*hf

theorem smoothPlaneSeries (s z h f : ℝ)
    (hs : 0.29989 ≤ s ∧ s ≤ 0.300185) (hz : 0.28995 ≤ z)
    (hh : h ≤ 0.152735) (hf : 0.02734 ≤ f ∧ f ≤ 0.027835) :
    z-h-f-0.05 ≥ 0.05938 ∧ 1-3*s ≥ 0.099445 ∧
    f-s+0.05 ≤ -0.222055 := by
  rcases hs with ⟨_,_⟩
  rcases hf with ⟨_,_⟩
  repeat' first | apply And.intro | linarith

theorem smoothPlaneLargeDivisor (N V S k : ℝ) (hk : 0 < k)
    (hn : 0 < N) (hv : 0 < V) (hs : 0 < S) :
    (N/k*N*S*V*S^2)/(N^2*S^3*V)=1/k := by field_simp

theorem smoothPlaneSignedCost (U K E : ℝ)
    (hu : 0 ≤ U) (he : |U-K| ≤ E) : |K| ≤ U+E := by
  rw [abs_le] at he ⊢
  constructor <;> linarith

end GoldbachCollab.MajorBridge
end
