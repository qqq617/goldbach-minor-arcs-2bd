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


theorem productFrequencySieve (C Z d : ℝ) (hd : 0 < d) :
    (Z/d+(C/d)^2)*d=Z+C^2/d := by
  field_simp

theorem productFrequencyLift (r x v d : ℝ)
    (hr : 0 < r) (hd : 0 < d) :
    d*v*x/(d*r)=v*x/r := by
  field_simp

theorem productFrequencySeparation (a b r t : ℝ)
    (hr : 0 < r) (ht : 0 < t) :
    a/r-b/t=(a*t-b*r)/(r*t) := by
  field_simp

theorem productFrequencyScale (N S H G F : ℝ)
    (hn : 0 < N) (hs : 0 < S) (hg : 0 < G) (hf : 0 < F) :
    (G^2/(F*N^2*S^3))^2*(N*S*N/G)*(N*S)^2*(S*H)^2=
      (G/F)^2*H^2*G/S := by
  field_simp

theorem productFrequencyZero (N S H G F : ℝ)
    (hn : 0 < N) (hs : 0 < S) (hf : 0 < F) :
    (G^2/(F*N^2*S^3))*N*(N*S)*(S*H)=G^2*H/(F*S) := by
  field_simp

theorem productFrequencySize (z s q f h : ℝ)
    (hz : 0.28995 ≤ z ∧ z ≤ 0.29005)
    (hs : 0.29989 ≤ s ∧ s ≤ 0.300185)
    (hq : 0.5624 ≤ q ∧ q ≤ 0.5625)
    (ef : f=z+s-q) (eh : h=z+s+q-1) :
    2*h+f-s ≤ 0.033020 ∧ f+h-s ≤ -0.11942 ∧
    s+h-2*z ≤ -0.12698 := by
  obtain ⟨a,b⟩ := hz
  obtain ⟨c,d⟩ := hs
  obtain ⟨e,j⟩ := hq
  constructor
  · linarith
  · constructor <;> linarith

theorem productFrequencySparse (s h f g : ℝ)
    (hh : 2*h+f-s ≤ 0.033020) (hg : g ≤ f) :
    2*(g-f)+2*h+g-s-0.034 ≤ -0.00098 := by linarith

theorem productFrequencyGcd (z s g : ℝ)
    (hz : 0.28995 ≤ z) (hs : 0.29989 ≤ s) (hg : 0 ≤ g) :
    2*z+s-g-2*(z+s) ≤ -0.29989 ∧ -z ≤ -0.28995 := by
  constructor <;> linarith

end GoldbachCollab.MajorBridge
end
