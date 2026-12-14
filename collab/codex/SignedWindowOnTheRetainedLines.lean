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

theorem lineWindowOdd (m g : ℤ) (s : ℤ)
    (hm : s ∣ m) (a b : ℤ)
    (hz : s ∣ m*a+g*b) : s ∣ g*b := by
  simpa using dvd_sub hz (dvd_mul_of_dvd_left hm a)

theorem lineWindowUnit (m g d l : ℤ) (h : m*d+g*l=0) :
    d ∣ g*l := by
  use -m
  linear_combination h

theorem lineWindowCorner (m g F : ℝ) (h : 1 ≤ m^2) :
    1 ≤ m^2+(g/F)^2 := by nlinarith [sq_nonneg (g/F)]

theorem lineWindowMajor (g K F : ℝ) (hF : 0 < F) (hg : 0 ≤ g)
    (hk : g ≤ K*F) :
    1 ≤ (1:ℝ)^2+(g/F)^2 ∧ 1+(g/F)^2 ≤ 1+K^2 := by
  have h := (div_le_iff₀ hF).mpr hk
  have h0 : 0 ≤ g/F := div_nonneg hg (le_of_lt hF)
  constructor <;> nlinarith

theorem lineWindowZeroAxis (p F T : ℝ) (hp : 0 ≤ p) (ht : 0 ≤ T) :
    F - 2*p*T ≤ F := by nlinarith

theorem lineWindowAnti (s t F x y : ℝ)
    (hs : 0 < s) (ht : 0 < t) (hf : 0 < F) :
    let Q := s*t
    (y/Q)^2+(F*(x/Q))^2 = (F*x/Q)^2+(y/Q)^2 ∧
    F/Q^2*Q = F/Q ∧ F/Q*(Q/F)*Q = Q := by
  dsimp
  refine ⟨?_, ?_, ?_⟩
  · ring
  · field_simp
  · field_simp

theorem lineWindowRatio (S F H T : ℝ) (hs : 0 < S) (hf : 0 < F)
    (ht : 0 < T) :
    T*(S^2+F*S*H)/(T*F*S^2)=1/F+H/S := by
  field_simp

theorem lineWindowDeficit (W K X M E : ℝ)
    (hr : |W+K-M| ≤ E) (hx : X ≤ W+E) :
    X ≤ M-K+2*E := by
  rw [abs_le] at hr
  linarith

end GoldbachCollab.MajorBridge
end
