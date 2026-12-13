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


/-! Additive phases, lengths of the major arcs, and bilinear costs in 427. -/

theorem refdil_phase (n m A d e : ℤ) (α : ℝ)
    (h : n + m = A*d*e) :
    (n:ℝ)*α + (m:ℝ)*α - (d:ℝ)*e*(A*α) = 0 := by
  have hr : (n:ℝ)+m=(A:ℝ)*d*e := by exact_mod_cast h
  linear_combination α*hr

theorem refdil_converse (n m A d e : ℤ) (h : n + m - d*e*A = 0) :
    n + m = A*d*e := by linear_combination h

theorem refdil_spacing (q a b r : ℝ) (hq : 0 < q)
    (hsep : 1 ≤ a) (hr : r ≤ q/2) (hb : 0 ≤ b) (h : b ≤ 1/q^2) :
    1/(2*q) ≤ a/q - r*b := by
  have t : r*b ≤ q/2 * (1/q^2) :=
    (mul_le_mul_of_nonneg_right hr hb).trans (mul_le_mul_of_nonneg_left h (by positivity))
  have eq : q/2 * (1/q^2)=1/(2*q) := by field_simp
  rw [eq] at t
  have aux : 1/(2*q)+1/(2*q) ≤ a/q := by field_simp; linarith
  linarith

theorem refdil_bilinear (D E q : ℝ) (hd : 0 < D) (he : 0 < E) (hq : 0 < q) :
    (1 + E/q)*(D+q)/(D*E) = 1/D + 1/E + 1/q + q/(D*E) := by
  field_simp
  ring

theorem refdil_minor (D E q P : ℝ) (hp : 0 < P) (hd : P ≤ D) (he : P ≤ E)
    (hq : P ≤ q) (h : q ≤ D*E/P) :
    1/D + 1/E + 1/q + q/(D*E) ≤ 4/P := by
  have a := one_div_le_one_div_of_le hp hd
  have b := one_div_le_one_div_of_le hp he
  have c := one_div_le_one_div_of_le hp hq
  have d : q/(D*E) ≤ 1/P := by
    rw [div_le_div_iff₀ (mul_pos (hp.trans_le hd) (hp.trans_le he)) hp,one_mul]
    exact (le_div_iff₀ hp).mp h
  rw [show (4:ℝ)/P=1/P+1/P+1/P+1/P by ring]
  linarith

theorem refdil_arc (A q n ξ : ℝ) (ha : 0 < A) (hq : 0 < q) :
    ξ - n/(A*q) = (A*ξ-n/q)/A := by field_simp

theorem refdil_width (A D E p q : ℝ) (ha : 0 < A) (hd : 0 < D)
    (he : 0 < E) (hp : 0 < p) (hq : 0 < q) :
    1/(q*(D*E/(2*p)))/A = 2*p/(q*(A*D*E)) := by field_simp

theorem refdil_residue (n r Q h a : ℤ) (hn : n=r+Q*h) :
    a*n=a*r+Q*(a*h) := by linear_combination a*hn

theorem refdil_dyad (A D E d e n : ℝ) (ha : 0 < A) (hd : 0 < D)
    (he : 0 < E) (hd' : 0 < d) (he' : 0 < e) :
    (n/(A*D*E))/(d*e/(D*E))=n/(A*d*e) := by field_simp

theorem refdil_harmonic (X n : ℝ) (hx : 0 < X) (hn : 0 < n) :
    1/X * (1/(n/X))=1/n := by field_simp

end GoldbachCollab.MajorBridge
end
