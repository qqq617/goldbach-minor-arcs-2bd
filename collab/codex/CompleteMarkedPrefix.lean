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


theorem cmp_split (a e h : ℕ) (he : 0 < e) (hc : e ∣ a*h) :
    e / Nat.gcd e a ∣ h := by
  let g := Nat.gcd e a
  have hg : 0 < g := Nat.gcd_pos_of_pos_left a he
  have h1 : g*(e/g)=e := Nat.mul_div_cancel' (Nat.gcd_dvd_left _ _)
  have h2 : g*(a/g)=a := Nat.mul_div_cancel' (Nat.gcd_dvd_right _ _)
  have hh : g*(e/g) ∣ g*(a/g*h) := by
    rwa [h1,←Nat.mul_assoc,h2]
  exact (Nat.coprime_div_gcd_div_gcd (m:=e) (n:=a) hg).dvd_of_dvd_mul_left
    (Nat.dvd_of_mul_dvd_mul_left hg hh)

theorem cmp_inverse (a h d j : ℕ) (hd : 0 < d)
    (ha : d ∣ a) (hj : j ∣ h) (hc : Nat.Coprime a h) :
    d*j ∣ a*h ∧ Nat.gcd (d*j) a=d ∧ d*j/Nat.gcd (d*j) a=j ∧ Nat.Coprime d j := by
  have hja := hc.symm.of_dvd_left hj
  have hh : Nat.gcd (d*j) a=d :=
    (hja.gcd_mul_right_cancel d).trans (Nat.gcd_eq_left ha)
  exact ⟨mul_dvd_mul ha hj,hh,by rw [hh,Nat.mul_div_cancel_left _ hd],
    (hja.of_dvd_right ha).symm⟩

theorem cmp_long_factor (a h b d j : ℕ) (hd : d ∣ a)
    (hj : j ∣ h) (hc : Nat.Coprime a h) (hb : Nat.Coprime b a) :
    b*(d*j) ∣ a*h ↔ b*j ∣ h := by
  constructor
  · intro hz
    have h1 : b*j ∣ a*h := by
      apply dvd_trans _ hz
      rw [show b*(d*j)=d*(b*j) by ring]
      exact dvd_mul_left _ _
    have h2 : Nat.Coprime (b*j) a := hb.mul_left (hc.symm.of_dvd_left hj)
    exact h2.dvd_of_dvd_mul_left h1
  · intro h1
    rw [show b*(d*j)=d*(b*j) by ring]
    exact mul_dvd_mul hd h1

theorem cmp_marker_average {I : Type*} (s : Finset I) (h : 0 < s.card)
    (w : ℝ) : ∑ _x ∈ s, w / (s.card : ℝ) = w := by
  have hc : (s.card : ℝ) ≠ 0 := by positivity
  rw [Finset.sum_const,nsmul_eq_mul]
  field_simp

theorem cmp_center {R : Type*} [Field R] (b u v : R) (hb : b ≠ 0) :
    (v-u/b)+b⁻¹*u=v := by
  field_simp
  ring

theorem cmp_lcm_recovery (s d j : ℕ) (hd : d ∣ s) (h : Nat.Coprime j s) :
    Nat.lcm (d*j) s = j*s := by
  have hg : Nat.gcd (d*j) s=d := (h.gcd_mul_right_cancel d).trans (Nat.gcd_eq_left hd)
  rcases d.eq_zero_or_pos with hh|hh
  · subst d
    have hs : s = 0 := by simpa using hd
    simp [hs]
  apply Nat.eq_of_mul_eq_mul_left hh
  calc
    _ = Nat.gcd (d*j) s * Nat.lcm (d*j) s := by rw [hg]
    _ = _ := by rw [Nat.gcd_mul_lcm]; ring

theorem cmp_prefix_range (r v s : ℝ)
    (hr : r ≤ 250) (hn : 990 ≤ v+r) (hs : s ≤ 4) :
    2*(1000/16+s) < v ∧ 120 < 127 ∧ v > 730 := by
  constructor
  · linarith
  · exact ⟨by norm_num,by linarith⟩

end GoldbachCollab.MajorBridge
end
