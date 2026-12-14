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


theorem ada_expansion (A a b x z h : ℤ)
    (ha : A-x=a*h) (hb : A-z=b*h) :
    b*x-a*z=A*(b-a) := by
  linear_combination -b*ha + a*hb

theorem ada_reverse (A a b x z i j : ℤ)
    (hu : i*a+j*b=1) (h : b*x-a*z=A*(b-a)) :
    A-x=a*(i*(A-x)+j*(A-z)) ∧ A-z=b*(i*(A-x)+j*(A-z)) := by
  constructor
  · linear_combination (x-A)*hu - j*h
  · linear_combination (z-A)*hu + i*h

theorem ada_shifted_index (A a b x z t : ℤ)
    (h : b*x-a*z=A*t) :
    b*(A-x)-a*(A-z) = A*(b-a-t) := by
  linear_combination -h

theorem ada_padded_det (A a b D m n r s t : ℤ)
    (h : b*(m*n)-a*(r*s)=A*t) :
    (D*b*m)*n-s*(D*a*r) = A*D*t := by
  linear_combination D*h

theorem ada_nonzero (a b x z p : ℤ) (hb : p ∣ b)
    (h : ¬p ∣ a*z) : b*x-a*z ≠ 0 := by
  intro he
  apply h
  rw [← sub_eq_zero.mp he]
  exact dvd_mul_of_dvd_left hb _

theorem ada_unpad_measure (p V d z : ℝ)
    (hp : p ≠ 0) (hv : V ≠ 0) (hd : d ≠ 0) :
    z/(d*p)/(V*V) = 1/(p*V)*(z/d/V) := by
  field_simp

theorem ada_arc_core (a b u : ℝ) (ha : |a| ≤ 4) (hb : |b| ≤ 4)
    (hu : |u| ≤ 2) : |u*a*b| ≤ 32 := by
  rw [abs_mul,abs_mul]
  have hh := mul_le_mul hu ha (abs_nonneg _) (by norm_num)
  have h := mul_le_mul hh hb (abs_nonneg _) (by norm_num)
  norm_num at h
  exact h

theorem ada_change_frequency (a b x z A Y w : ℝ)
    (ha : a ≠ 0) (hb : b ≠ 0) (hA : A ≠ 0) (hY : Y ≠ 0) :
    (w*a*b/Y^2)*((A-x)/(a*(A/Y))-(A-z)/(b*(A/Y))) =
    w*(b*(A-x)-a*(A-z))/(A*Y) := by
  field_simp

theorem ada_gram_scale (A a b Y : ℝ)
    (ha : a ≠ 0) (hb : b ≠ 0) (hA : A ≠ 0) (hY : Y ≠ 0) :
    1/A*(1/Y)*(Y^2/(a*b)) = 1/(A/Y)*(1/a)*(1/b) := by
  field_simp

theorem ada_raw_cost (K G : ℝ) (hk : 200*(G+2) < K) :
    (2-K/100)/2 < -G-1 := by linarith

theorem ada_rank_cost (N r C G : ℝ)
    (hg : 2*r*(C+G) ≤ N) :
    -G*(N-2*r)+2*C*r ≤ -(G-1)*N := by linarith

end GoldbachCollab.MajorBridge
end
