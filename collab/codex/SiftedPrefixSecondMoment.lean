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


theorem spsm_bad_roots (A p b i c : ℤ) (hb : b*i ≡ 1 [ZMOD p]) :
    b*c ≡ A [ZMOD p] ↔ c ≡ i*A [ZMOD p] := by
  constructor
  · intro h
    have h1 := h.mul_left i
    rw [show i*(b*c)=b*i*c by ring] at h1
    simpa using (hb.mul_right c).symm.trans h1
  · intro h
    have h1 := h.mul_left b
    rw [←mul_assoc] at h1
    simpa using h1.trans (hb.mul_right A)

theorem spsm_distinct (A b p c : ℤ) (ha : ¬ A ≡ 0 [ZMOD p])
    (h : b*c ≡ A [ZMOD p]) : ¬ c ≡ 0 [ZMOD p] := by
  intro hc
  apply ha
  simpa using h.symm.trans (hc.mul_left b)

theorem spsm_missing_factor (p : ℝ) (hp : 1 < p) :
    (1-1/p)*(p/(p-1))=1 := by
  have hx : p ≠ 0 := by linarith
  have hy : p-1 ≠ 0 := by linarith
  field_simp

theorem spsm_local_harmonic (p : ℝ) (hp : 1 < p) :
    1+1/(p-1)=p/(p-1) := by
  have h : p-1 ≠ 0 := by linarith
  field_simp
  ring

theorem spsm_remove_prime (t : ℝ) (k : ℕ) :
    t^(k+1)-t*t^k=0 := by rw [pow_succ,mul_comm,sub_self]

theorem spsm_square_expansion {I : Type*} (s : Finset I) (w : I → ℝ) :
    (∑ i ∈ s, w i)^2 = ∑ i ∈ s, ∑ j ∈ s, w i*w j := by
  rw [pow_two,Finset.sum_mul]
  simp only [Finset.mul_sum]

theorem spsm_sieve_room (r b : ℝ)
    (hr : r ≤ 250) (hb : b ≤ 500) :
    2*(1000/16)+100 ≤ 1000-r-b := by linarith

theorem spsm_bilinear_cost (t g : ℝ) :
    1+((-1-g)+(-1-g+3*(t-g)))/2 = -g+3/2*(t-g) := by ring

theorem spsm_near_half (t g ε : ℝ)
    (ht : t ≤ 1/2) (hg : 1/2-ε < g) :
    -g+3/2*(t-g) < -(1/2)+5/2*ε := by linarith

theorem spsm_strip (t g w ε : ℝ)
    (ht : t ≤ 1/2) (hg : 1/2-ε < g)
    (hw : w ≤ 1/2-4*ε) : w-g+3/2*(t-g) < -3/2*ε := by linarith

end GoldbachCollab.MajorBridge
end
