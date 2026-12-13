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

theorem ch_complete (h t a b x y L k : ℤ) (hkt : h*t-1=L*k) :
    L ∣ h*x*y+a*x+b*y - (h*(x+t*b)*(y+t*a) - t*a*b) := by
  refine ⟨-k*(a*x+b*y+t*a*b), ?_⟩
  linear_combination -(a*x+b*y+t*a*b) * hkt

theorem ch_determinant (i k u w n B C T : ℝ) (ht : 0 < T)
    (h : u*w-i*k=n) :
    C*u/T*(B*w/T) - B*i/T*(C*k/T) = B*C*n/T^2 := by
  rw [← h]
  field_simp

theorem ch_fourier_cost (u d L T B C R : ℝ)
    (hd : 0 < d) (hl : 0 < L) (ht : 0 < T) (hb : 0 < B)
    (hc : 0 < C) (hr : 0 < R) (hu : u=d*L) :
    (1/(T^2*R))*(T^2/(B*C*u^2))*(C*u/T)*d = 1/(B*T*R*L) := by
  rw [hu]
  field_simp

theorem ch_tolerance (B C u T a x : ℝ)
    (hb : 0 < B) (hc : B ≤ C) (hu : 0 < u) (ht : 0 < T)
    (h : |(a-u*x)*T/(u*B)| ≤ T/(C*u)) :
    |a-u*x| ≤ 1 := by
  have hcp := lt_of_lt_of_le hb hc
  rw [abs_div, abs_of_pos (mul_pos hu hb), abs_mul, abs_of_pos ht] at h
  field_simp at h
  nlinarith

theorem ch_large_divisor (M N V U p : ℝ) (hm : 0 ≤ M) (hn : 0 ≤ N)
    (hv : 0 < V) (hu : U ≤ p*V) :
    U*(V*M + N*M)/V ≤ U*M+p*N*M := by
  rw [div_le_iff₀ hv]
  nlinarith [mul_le_mul_of_nonneg_right hu (mul_nonneg hn hm)]

#print axioms ch_complete
#print axioms ch_determinant
#print axioms ch_fourier_cost
#print axioms ch_tolerance
#print axioms ch_large_divisor

end GoldbachCollab.MajorBridge
end
