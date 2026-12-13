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


/-! Local integer reductions and estimates for note 426. -/

theorem shiftclasses_strip (j g n : ℕ) (hg : 0 < g) :
    j ∣ g*n ↔ j / Nat.gcd j g ∣ n := by
  have hp := Nat.gcd_pos_of_pos_right j hg
  have hj := Nat.mul_div_cancel' (Nat.gcd_dvd_left j g)
  have hv := Nat.mul_div_cancel' (Nat.gcd_dvd_right j g)
  have hc := Nat.coprime_div_gcd_div_gcd (m := j) (n := g) hp
  constructor
  · intro h
    apply hc.dvd_of_dvd_mul_left
    apply Nat.dvd_of_mul_dvd_mul_left hp
    rwa [hj, ← mul_assoc, hv]
  · intro h
    have hh := mul_dvd_mul_left (Nat.gcd j g) (dvd_mul_of_dvd_right h (g / Nat.gcd j g))
    rwa [hj, ← mul_assoc, hv] at hh

theorem shiftclasses_product (j k g n : ℕ) (hg : 0 < g) (hk : k.Coprime g) :
    j*k ∣ g*n ↔ j / Nat.gcd j g * k ∣ n := by
  have hp := Nat.gcd_pos_of_pos_right j hg
  have hj := Nat.mul_div_cancel' (Nat.gcd_dvd_left j g)
  have hv := Nat.mul_div_cancel' (Nat.gcd_dvd_right j g)
  have hc := Nat.coprime_div_gcd_div_gcd (m := j) (n := g) hp
  have ht : k.Coprime (g / Nat.gcd j g) := hk.coprime_dvd_right (Nat.div_dvd_of_dvd
    (Nat.gcd_dvd_right j g))
  constructor
  · intro h
    apply (hc.mul_left ht).dvd_of_dvd_mul_left
    apply Nat.dvd_of_mul_dvd_mul_left hp
    simpa only [← mul_assoc, hj, hv] using h
  · intro h
    have hh := mul_dvd_mul_left (Nat.gcd j g) (dvd_mul_of_dvd_right h (g / Nat.gcd j g))
    simpa only [← mul_assoc, hj, hv] using hh

theorem shiftclasses_record (d t g n : ℕ) (hd : d.Coprime g) (ht : d.Coprime t) :
    d ∣ g*n ∧ t ∣ n ↔ d*t ∣ n := by
  constructor
  · rintro ⟨h,k⟩
    exact ht.mul_dvd_of_dvd_of_dvd (hd.dvd_of_dvd_mul_left h) k
  · intro h
    exact ⟨dvd_mul_of_dvd_right ((dvd_mul_right d t).trans h) g, (dvd_mul_left t d).trans h⟩

theorem shiftclasses_remove (p k m : ℕ) (hp : k.Coprime p) :
    k ∣ p * m ↔ k ∣ m :=
  ⟨fun h => hp.dvd_of_dvd_mul_left h, fun h => dvd_mul_of_dvd_right h p⟩

theorem shiftclasses_energy {ι : Type*} (t : Finset ι) (a : ι → ℝ) :
    (∑ i ∈ t, a i)^2 ≤ (t.card : ℝ) * ∑ i ∈ t, (a i)^2 := by
  simpa using (sum_mul_sq_le_sq_mul_sq t (fun _ => (1:ℝ)) a)

theorem shiftclasses_main (N l k w : ℝ) (hl : 0 < l) (hk : 0 < k) :
    N/(l*k)*w-1/k*(N/l*w) = 0 := by
  field_simp
  ring

theorem shiftclasses_center (a b x y f p k : ℝ) :
    a - x/f = (a - b/k) + (b - y/p)/k + (y/p)/k - x/f := by ring

theorem shiftclasses_good (X g P Q : ℝ) (hg : 0 < g) (hp : 0 < P) (hq : 0 < Q) :
    (P*(X/(g*P)))^2 / (Q/g) = X^2/Q / g := by field_simp

theorem shiftclasses_length (x g r b : ℝ) (hx : 1 ≤ x) (hg : g ≤ 1/100)
    (hr : r ≤ 1/1000) (hb : b ≤ 3/5) :
    389/1000 ≤ x-g-r-b := by linarith

theorem shiftclasses_saving (y q : ℝ) (hy : 389/1000 ≤ y) (hq : q ≤ 1001/1000) :
    2*y/3 + q/9 + 1/1000 ≤ y - 17/1000 := by linarith

theorem shiftclasses_margin :
    (1:ℝ)/9 - (39/100)/3 = -17/900 := by norm_num

end GoldbachCollab.MajorBridge
end
