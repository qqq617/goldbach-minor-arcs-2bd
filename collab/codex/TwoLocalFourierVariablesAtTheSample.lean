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


theorem localPairDifference (x r h g p d a b : ℤ)
    (ha : p*x-h=r*a) (hb : d*x-g=r*b) :
    h*d-g*p=r*(p*b-d*a) := by
  linear_combination p*hb-d*ha

theorem localPairUnique (x r h g p d a b : ℤ)
    (ha : p*x-h=r*a) (hb : d*x-g=r*b)
    (hl : -r < h*d-g*p) (hu : h*d-g*p < r) :
    h*d=g*p := by
  have h0 : h*d-g*p=r*(p*b-d*a) := localPairDifference x r h g p d a b ha hb
  have hl' : -1 < p*b-d*a := by
    by_contra! hw
    nlinarith
  have hu' : p*b-d*a < 1 := by
    by_contra! hw
    nlinarith
  have hw : p*b-d*a=0 := by omega
  nlinarith

theorem localPairFractionGap (a b m d : ℝ) (hm : 0 < m) (hd : 0 < d) :
    a/m-b/d=(a*d-b*m)/(m*d) := by
  field_simp

theorem localPairFourierShift (a b h m u d : ℤ)
    (e : h=m*d) (f : b=a*d) : b*u*m=a*u*h := by
  linear_combination u*m*f-a*u*e

theorem localPairLowArc (M G N : ℝ)
    (hm : 0 < M) (hg : 0 < G) (hn : 0 < N) :
    M^2/N*(G/M)*(N/G)^2=N*M/G := by field_simp

theorem localPairSecondArc (M N z : ℝ)
    (hm : 0 < M) (hn : 0 < N) :
    M^2/N*z*(N/M)^2=N*z := by field_simp

theorem localPairNormalization (N S H : ℝ)
    (hn : 0 < N) (hs : 0 < S) :
    ((N*S)*N)*((N*S)^2*(S*H)^2)/(N^2*S^3)^2=H^2/S := by
  field_simp

theorem localPairMargin (z s h f : ℝ)
    (hz : 0.28995 ≤ z) (hs : 0.29989 ≤ s)
    (hh : 2*h-s ≤ 0.005285) (hf : f ≤ 0.027835) :
    0.28 < min z s ∧ 2*f+0.0001 < z ∧
    2*h-s-0.006 ≤ -0.000715 ∧
    2*h-s-0.0054 ≤ -0.000115 := by
  rw [lt_min_iff]
  exact ⟨⟨by linarith, by linarith⟩,by linarith,by linarith,by linarith⟩

end GoldbachCollab.MajorBridge
end
