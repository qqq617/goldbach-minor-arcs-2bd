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


theorem freeSolutionLift (d x g c m : ℤ)
    (h : c ∣ d*x-g) : c ∣ (m*d)*x-m*g := by
  obtain ⟨t,e⟩ := h
  refine ⟨m*t,?_⟩
  linear_combination m*e

theorem freeSolutionPeriod (A k Q x h d j c : ℤ)
    (e : c*j=A*k+d*h*Q) :
    (A*k+h*d*Q)*x=c*(j*x) := by linear_combination -x*e

theorem freeSolutionDifference (a b s t u v m n c : ℤ)
    (hu : u*s=1+m*c) (hv : v*t=1+n*c) :
    (a*u-b*v)*s*t-(a*t-b*s)=c*(a*m*t-b*n*s) := by
  linear_combination a*t*hu-b*s*hv

theorem freeSolutionNewCoprime (A k Q d h c x y z : ℤ)
    (hu : x*(A*k)+y*Q=1) (hh : c*z=A*k+d*h*Q) :
    (x*z)*c+(y-x*d*h)*Q=1 := by
  linear_combination hu+x*hh

theorem freeSolutionAmplifier (N S G F K : ℝ)
    (hf : 0 < F) (hk : 0 < K) (hn : 0 < N) (hs : 0 < S) :
    (N^2*S*G/F)/((N^2*S^2)^2*K)=G/(F*K*N^2*S^3) := by
  field_simp

theorem freeSolutionPoissonFactor (N S G F K : ℝ)
    (hf : 0 < F) (hk : 0 < K) (hn : 0 < N) (hs : 0 < S) (hg : 0 < G) :
    G/(F*K*N^2*S^3)*(N*S/(N*S/(K*G)))=G^2/(F*N^2*S^3) := by
  field_simp

theorem freeSolutionDiagonal (N S H G F K : ℝ)
    (hf : 0 < F) (hk : 0 < K) (hn : 0 < N) (hs : 0 < S) :
    G/(F*K*N^2*S^3)*((N*S)*(N*K)*(K*G)*(S*H))=K*G^2*H/(F*S) := by
  field_simp

theorem freeSolutionZero (N S H G F K : ℝ)
    (hf : 0 < F) (hn : 0 < N) (hs : 0 < S) :
    G^2/(F*N^2*S^3)*((N*K)*(S*H)^2)=K*G^2*H^2/(F*N*S) := by
  field_simp

theorem freeSolutionSlack (z s f h : ℝ)
    (hz : 0.28995 ≤ z) (hs : 0.29989 ≤ s)
    (hf : f ≤ 0.027835) (hh : h ≤ 0.152735) :
    0.118+f+h-s ≤ -0.00132 ∧
    0.118+f+2*h-z-s ≤ -0.138535 := by
  constructor <;> linarith

end GoldbachCollab.MajorBridge
end
