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


/- Affine inequalities on the closed box in 437. -/

theorem bdil_zero (s t n m : ℤ)
    (hinv : ∃ u, u*t ≡ 1 [ZMOD s])
    (hn : 0 < n) (hns : n < s) (h : n*t=m*s) : False := by
  obtain ⟨u,hu⟩ := hinv
  have hz : u*t*n ≡ 0 [ZMOD s] := by
    rw [Int.modEq_iff_dvd, zero_sub, dvd_neg, show u*t*n=u*(n*t) by ring, h]
    exact dvd_mul_of_dvd_right (dvd_mul_left s m) u
  have hw : n ≡ 0 [ZMOD s] := by
    simpa only [one_mul] using (hu.symm.mul_right n).trans hz
  rw [Int.modEq_iff_dvd, zero_sub, dvd_neg] at hw
  exact (not_le.mpr hns) (Int.le_of_dvd hn hw)

theorem bdil_same (x y z p e g : ℝ)
    (hx : 22999/100000 ≤ x) (hy : x ≤ y) (hz : y ≤ z)
    (hz' : z ≤ 23001/100000) (hp : 49999/100000 ≤ p) (hp' : p ≤ 1/2)
    (he : 6249/100000 ≤ e) (he' : e ≤ 625/10000) (hg : 0 ≤ g) (hg' : g ≤ 51/10000) :
    let q := p+e
    let f := 1-y-z-p-g
    let h := 2*q+f-1
    let F := f-16/1000
    let H := h+16/1000
    2*F+H-x ≤ -92/100000 ∧
    F+2*H-(q+f) ≤ -21/100 ∧
    2*F+2*H-(q+f)+1/4+F/4-x/2 ≤ -513/10000 ∧
    7/64*(1+f) ≤ x/2-12/10000 ∧
    2*x-(1+F)/2 ≤ -494/10000 ∧
    7/32*(H+x) ≤ h ∧
    H < x := by
  dsimp
  refine ⟨?_,?_,?_,?_,?_,?_,?_⟩ <;> linarith

theorem bdil_cross (x y z p e g : ℝ)
    (hx : 22999/100000 ≤ x) (hy : x ≤ y) (hz : y ≤ z)
    (hz' : z ≤ 23001/100000) (hp : 49999/100000 ≤ p) (hp' : p ≤ 1/2)
    (he : 6249/100000 ≤ e) (he' : e ≤ 625/10000) (hg : 0 ≤ g) (hg' : g ≤ 51/10000) :
    let q := p+e
    let f := 1-y-z-p-g
    let h := 2*q+f-1
    let F := f-16/1000
    let r := 16/1000+x-h
    809/10000 ≤ r ∧ r ≤ 862/10000 ∧
    x < 25/32*(2*x-h) ∧
    0 < 1/4+F/4-x ∧
    q+f+3*x/2-1+1/4+f/4-x ≤ -224/10000 ∧
    q+f+3*x/2-1+1/4+F/4-x+3/2*(16/1000) ≤ -2477/1000000 := by
  dsimp
  refine ⟨?_,?_,?_,?_,?_,?_⟩ <;> linarith

theorem bdil_ratio (D C P S H G : ℝ) (hd : 0 < D) (hc : 0 < C)
    (hs : 0 < S) (hg : 0 < G) :
    (D*S*P^2*S^2*H)/(C*D*S^2/G) = (G*S*(P*H)/C)*P := by
  field_simp

theorem bdil_cost (q f x a : ℝ) :
    q+f+3*x/2-1+1/4+(f-a)/4-x+3*a/2 =
      q+5*f/4+x/2-3/4+5*a/4 := by ring

end GoldbachCollab.MajorBridge
end
