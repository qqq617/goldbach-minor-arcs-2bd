import Mathlib.Data.Nat.Prime.Basic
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

theorem motm_true (a h j k : ℕ)
    (hj : Nat.Coprime j a) (hk : Nat.Coprime k a) :
    j*k ∣ a*h ↔ j*k ∣ h :=
  ⟨(hj.mul_left hk).dvd_of_dvd_mul_left, fun h1 => dvd_mul_of_dvd_right h1 a⟩

theorem motm_center (a h j : ℕ) (hj : Nat.Coprime j a) :
    j ∣ a*h ↔ j ∣ h :=
  ⟨hj.dvd_of_dvd_mul_left, fun h1 => dvd_mul_of_dvd_right h1 a⟩

theorem motm_square (p a h j : ℕ)
    (ha : p ∣ a) (hj : p ∣ j) (hh : j ∣ h) :
    p^2 ∣ a*h := by
  rw [pow_two]
  exact mul_dvd_mul ha (dvd_trans hj hh)

theorem motm_read (p j k z : ℕ) (hp : Nat.Prime p)
    (hk : ¬ p ∣ k) :
    (p ∣ j*k*z ∧ ¬ p ∣ j) ↔ (p ∣ z ∧ ¬ p ∣ j) := by
  constructor
  · rintro ⟨hh,hj⟩
    exact ⟨(hp.dvd_mul.mp hh).resolve_left
      (fun hd => (hp.dvd_mul.mp hd).elim hj hk),hj⟩
  · rintro ⟨hh,hj⟩
    exact ⟨dvd_mul_of_dvd_right hh _,hj⟩

theorem motm_union (p j a h : ℕ) (hp : Nat.Prime p)
    (hj : ¬ p ∣ j) :
    (p ∣ a*h ∧ ¬ p ∣ j) ↔ p ∣ a ∨ p ∣ h :=
  ⟨fun h1 => hp.dvd_mul.mp h1.1,fun h1 => ⟨hp.dvd_mul.mpr h1,hj⟩⟩

theorem motm_hits {ι : Type*} [DecidableEq ι] (p : ι)
    (u : Finset ι) (hp : p ∉ u) (w : ℝ) :
    ∑ _a ∈ insert p u, w / (1+(u.card : ℝ)) = w := by
  rw [Finset.sum_const,nsmul_eq_mul,Finset.card_insert_of_notMem hp]
  push_cast
  rw [add_comm (u.card : ℝ)]
  field_simp

theorem motm_star_center (m j k p a : ℝ) (hj : j ≠ 0) (hk : k ≠ 0) :
    (a-m/k)+(m-p/j)/k+p/(j*k)=a := by
  field_simp
  ring

theorem motm_burgess (δ y g t q : ℝ) (hδ : 0 < δ)
    (hq : q ≤ 2/3-δ) (hh : y+g+t ≤ δ/2) :
    1/3+δ/2 ≤ 1-q-y-g-t ∧
    (2/3)*(1-q-y-g-t)+1/9+δ/24 < (1-q-y-g-t)-δ/10 := by
  constructor <;> linarith

theorem motm_rough_range (r q : ℝ)
    (hr : r ≤ 1/4) (hq : q ≤ 2/3) :
    1/12 ≤ 1-r-q := by linarith

end GoldbachCollab.MajorBridge
end
