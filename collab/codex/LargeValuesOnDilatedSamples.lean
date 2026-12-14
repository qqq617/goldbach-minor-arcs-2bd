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


theorem dilatedSampleDual (v k b : ℝ) (h : v^2 ≤ k*b*v) (hv : 0 < v) :
    v ≤ k*b := by
  apply le_of_mul_le_mul_right _ hv
  simpa only [pow_two] using h

theorem dilatedSampleFourth (a b : ℝ) :
    (a^2+b^2)^2 ≤ (a^4+b^4)*2 := by
  nlinarith [sq_nonneg (a^2-b^2)]

theorem dilatedSampleRad (a b c d : ℝ) :
   ((a+c)^2+(b+d)^2 + ((a-c)^2+(b-d)^2))/2 = a^2+b^2+c^2+d^2 := by ring

theorem dilatedSampleScale (N S H : ℝ) (hN : N ≠ 0) (hS : S ≠ 0) :
    ((N*S)^2*(S*H)^2 * (N*S*N))/(N^2*S^3)^2 = H^2/S := by field_simp

theorem dilatedSampleOne (N S : ℝ) :
    (N^2*S)*(N^2*S^3) = (N^2*S^2)^2 := by ring

theorem dilatedSampleGraph (S F N R : ℝ)
    (hp : 0 < N) (hs : 0 < S)
    (h1 : F*R ≤ S) (h2 : R ≤ N) (h3 : R ≤ S) :
    1+F*R/S+R/N+R/S ≤ 4 := by
  linarith [(div_le_iff₀ hs).mpr (show F*R ≤ 1*S by linarith),
            (div_le_iff₀ hp).mpr (show R ≤ 1*N by linarith),
            (div_le_iff₀ hs).mpr (show R ≤ 1*S by linarith)]

theorem dilatedSampleEndpoint (z s q : ℝ)
    (hz : z ≤ 29005/100000) (hs : s ≤ 300185/1000000)
    (hq : q ≤ 5625/10000) :
    2*(z+s+q-1)-s ≤ 5285/1000000 := by linarith

theorem dilatedSampleCountMargin (s f z : ℝ)
    (hs : 29989/100000 ≤ s) (hf : f ≤ 27835/1000000)
    (hz : 28995/100000 ≤ z) :
    27/100 < s-f ∧ 27/100 < z ∧ 27/100 < s := by
  constructor
  · linarith
  constructor <;> linarith

theorem dilatedSampleThreshold :
    (5285:ℝ)/1000000+2*(5/100000) = 5385/1000000 := by norm_num

end GoldbachCollab.MajorBridge
end
