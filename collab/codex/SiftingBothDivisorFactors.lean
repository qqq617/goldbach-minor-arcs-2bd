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

theorem sbdf_true (a b h d j : ℕ) (hd : d ∣ a) (hj : j ∣ h)
    (hc : Nat.Coprime a h) (hb : Nat.Coprime b a) :
    b*(d*j) ∣ a*h ↔ b*j ∣ h := by
  constructor
  · intro h1
    have hv : b*j ∣ a*h := dvd_trans (by
      rw [show b*(d*j)=d*(b*j) by ring]
      exact dvd_mul_left _ _) h1
    exact (hb.mul_left (hc.symm.of_dvd_left hj)).dvd_of_dvd_mul_left hv
  · intro hv
    rw [show b*(d*j)=d*(b*j) by ring]
    exact mul_dvd_mul hd hv

theorem sbdf_rough (a d j p : ℕ)
    (hd : d ∣ a) (hp : Nat.Coprime p a) :
    p ∣ d*j ↔ p ∣ j :=
  ⟨(hp.of_dvd_right hd).dvd_of_dvd_mul_left,
    fun hv => dvd_mul_of_dvd_right hv d⟩

theorem sbdf_cut (d j u : ℕ) (hj : 0 < j) :
    d*j ≤ u ↔ d ≤ u/j := (Nat.le_div_iff_mul_le hj).symm

theorem sbdf_separate {R : Type*} [CommMonoid R] (f : ℕ → R)
    (hf : ∀ i j, Nat.Coprime i j → f (i*j)=f i*f j)
    (a d h j : ℕ) (hd : d ∣ a) (hj : j ∣ h) (hc : Nat.Coprime a h)
    (x y : R) :
    f (d*j)*(x*y) = f d*x*(f j*y) := by
  rw [hf d j ((hc.of_dvd_left hd).of_dvd_right hj)]
  ac_rfl

theorem sbdf_coprime_both (p e f : ℕ) :
    Nat.Coprime p (e*f) ↔ Nat.Coprime p e ∧ Nat.Coprime p f :=
  ⟨fun h => ⟨h.of_dvd_right (dvd_mul_right _ _),h.of_dvd_right (dvd_mul_left _ _)⟩,
   fun h => h.1.mul_right h.2⟩

theorem sbdf_strip (A b r e t Δ : ℝ) (hb : b ≠ 0)
    (hr : r ≠ 0) (he : e ≠ 0) :
    (A/(r*b*e)*t)*(e*Δ*t) = A/(r*b)*Δ*t^2 := by
  field_simp

theorem sbdf_range (r b e : ℝ)
    (hr : r ≤ 1/4) (hb : b ≤ 1/2) (he : e ≤ 1/10) :
    3/20 ≤ 1-r-b-e ∧ b+e ≤ 3/5 := by
  constructor <;> linarith

theorem sbdf_logs (a c u : ℝ)
    (ha : 0 < a) (hc : 1/2-a/8 < c) (hu : u ≤ a/4) :
    -2*c+u < -1+a := by linarith

theorem sbdf_full_window (σ : ℝ) (hs : 0 < σ) :
    -1+σ/4+1-σ < -σ/2 := by linarith

end GoldbachCollab.MajorBridge
end
