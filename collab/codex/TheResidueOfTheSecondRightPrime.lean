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


theorem secondResidueShift (c d b y g w Z : ℤ)
    (hd : d=c*b+g*y) (hw : c ∣ d*w-1) (hZ : c ∣ y*Z-1) :
    c ∣ g*w-Z := by
  obtain ⟨m,hm⟩ := hw
  obtain ⟨n,hn⟩ := hZ
  refine ⟨Z*m-Z*b*w-n*g*w,?_⟩
  rw [hd] at hm
  linear_combination Z*hm-g*w*hn

theorem secondResidueRecovery (u r l g d b v c : ℤ)
    (hc : c=u*r) (hd : d=u-l*g) (hb : b*r=1+g*v) :
    d=c*b+g*(-l-u*v) := by
  rw [hd,hc]
  linear_combination -u*hb

theorem secondResidueFourier (c i N g b y : ℝ)
    (hn : 0 < N) (hc : 0 < c) (hg : 0 < g) :
    i*N/(g*c)*((c*b+g*y)/N) = i*b/g+i*y/c := by
  field_simp

theorem secondResiduePair (N S H g J : ℝ)
    (hn : 0 < N) (hs : 0 < S) (hg : 0 < g) :
    (N*S/g)*S^2*J*H/(N^2*S^3/g)=H*J/N := by field_simp

theorem secondResidueSingle (N s h g J : ℝ)
    (hn : 0 < N) (hs : 0 < s) (hg : 0 < g) :
    (N*s/g)*(s^2)*J*h^3/(N^2*(s^2)^3/g)=h^3*J/(N*s^3) := by field_simp

theorem secondResidueParameters (n s q f h : ℝ)
    (hn : 0.40990 ≤ n) (hn' : n ≤ 0.41010)
    (hs : 0.199815 ≤ s) (hs' : s ≤ 0.200060)
    (hq : 0.56240 ≤ q) (hq' : q ≤ 0.56250)
    (hf : f=n+s-q) (hh : h=n+s+q-1) :
    0.047215 ≤ f ∧ f ≤ 0.047760 ∧ 0.172115 ≤ h ∧ h ≤ 0.172660 ∧
    4*f<s ∧ 11*s<17*h := by
  repeat' first | apply And.intro | linarith

theorem secondResidueAllCosts (n s f h : ℝ) (hn : 0.40990 ≤ n)
    (hs : 0.199815 ≤ s)
    (hf : f ≤ 0.047760) (hh : h ≤ 0.172660) :
    h-s ≤ -0.027155 ∧ 2*h-n-s ≤ -0.264395 ∧
    h+(f+s)/2-n+1/4-s ≤ -0.063145 ∧
    3*h/2+f/2-n-s+1/4-s/2+(f+h)/2 ≤ -0.0665425 ∧
    h+(f+s)/2-n+1/4-s+f/2 ≤ -0.039265 := by
  repeat' first | apply And.intro | linarith

theorem secondResidueOldSpace (Q L D J : ℝ)
    (hq : 0 < Q) (hl : 0 < L) (hd : 1 ≤ D) :
    (1+(J/D)^2/(Q/L))/L ≤ 1/L+J^2/Q := by
  have hp : 0 < D := by linarith
  field_simp
  nlinarith [mul_le_mul_of_nonneg_right (show 1 ≤ D^2 by nlinarith) (show 0 ≤ J^2*L by positivity)]

end GoldbachCollab.MajorBridge
end
