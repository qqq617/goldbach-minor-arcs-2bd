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


/-! Fractional linear changes and shifted representatives in note 431. -/

theorem movco_row (m l b Y k z : ℤ) :
    (Y-m*k)-(b+l*k)*z=(Y-b*z)-(m+l*z)*k := by ring

theorem movco_det (A m l b Y k : ℤ) (ha : m*b+l*Y=A) :
    m*(b+l*k)+l*(Y-m*k)=A := by linear_combination ha

theorem movco_pole (A m l b Y z : ℤ) (ha : m*b+l*Y=A) :
    b*(m+l*z)+l*(Y-b*z)=A := by linear_combination ha

theorem movco_unique (A m l b Y k z w a : ℤ) (ha : m*b+l*Y=A)
    (hz : a ∣ Y-b*z-(m+l*z)*k) (hw : a ∣ Y-b*w-(m+l*w)*k) :
    a ∣ A*(z-w) := by
  rcases hz with ⟨p,hp⟩
  rcases hw with ⟨q,hq⟩
  refine ⟨(m+l*z)*q-(m+l*w)*p,?_⟩
  linear_combination (m+l*z)*hq - (m+l*w)*hp - (z-w)*ha

theorem movco_represent (l u v t a z : ℤ) (ht : a ∣ u*v*t+z) :
    l*a ∣ l*u*v*t+l*z ∧ u*v ∣ l*u*v*t := by
  rcases ht with ⟨w,hw⟩
  constructor
  · refine ⟨w,?_⟩
    linear_combination l*hw
  · refine ⟨l*t,?_⟩
    ring

theorem movco_mixed (l u T t a z : ℤ) (ht : a ∣ T*u*t+z) :
    l*a ∣ T*(l*u*t)+l*z ∧ u ∣ l*u*t := by
  rcases ht with ⟨w,hw⟩
  constructor
  · refine ⟨w,?_⟩
    linear_combination l*hw
  · refine ⟨l*t,?_⟩
    ring

theorem movco_freq (m A L l g u v i c t j : ℤ) (he : m*c = A*(1+L*g*u*i)) :
    j*(m+l*u*v*t)*c = A*j+L*u*(A*g*j*i)+l*u*v*c*(j*t) := by
  linear_combination j*he

theorem movco_moment (F K V : ℝ) (hk : 0 < K) (hv : 0 < V) :
    (F*K*V+F*V^2)/(K*V)^2 = F/(K*V)+F/K^2 := by
  field_simp

theorem movco_bounds (f g : ℝ) (hf : 3997/100000-g ≤ f)
    (hg : g ≤ 51/10000) (hg' : 0 ≤ g) :
    2*(16/1000)-f ≤ -28/10000 ∧
    153/10000-3*g < 16/1000 ∧ 16/1000 < 39/1000-g := by
  constructor
  · linarith
  · constructor <;> linarith

end GoldbachCollab.MajorBridge
end
