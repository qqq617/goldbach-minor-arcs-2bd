import Mathlib.NumberTheory.ArithmeticFunction.Moebius
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/-! Note 321. Dirichlet inverse up to a finite endpoint. -/
noncomputable section
open Finset ArithmeticFunction
namespace GoldbachCollab.MajorBridge

def overCut (Z : ℕ) : ArithmeticFunction ℤ :=
  ⟨fun n => if Z < n then 1 else 0, by simp⟩

def underCut (Z : ℕ) : ArithmeticFunction ℤ :=
  (↑zeta : ArithmeticFunction ℤ) - overCut Z

def cutSeries (Z k : ℕ) : ArithmeticFunction ℤ :=
  ∑ j ∈ range k, (moebius * overCut Z)^j

def cutInverse (Z k : ℕ) : ArithmeticFunction ℤ :=
  cutSeries Z k * moebius

theorem overCut_apply {Z n : ℕ} : overCut Z n = if Z < n then 1 else 0 := rfl

theorem underCut_one {Z : ℕ} (hz : 0 < Z) : underCut Z 1 = 1 := by
  simp [underCut, overCut_apply, Nat.not_lt.mpr hz, zeta_apply]

theorem underCut_above {Z n : ℕ} (hn : Z < n) : underCut Z n = 0 := by
  have hp := Nat.ne_of_gt (Nat.zero_le _ |>.trans_lt hn)
  simp [underCut, overCut_apply, hn, zeta_apply_ne hp]

theorem cutInverse_mul (Z k : ℕ) :
    cutInverse Z k * underCut Z = 1 - (moebius * overCut Z)^k := by
  rw [cutInverse, mul_assoc, underCut, mul_sub, moebius_mul_coe_zeta,
    cutSeries, geom_sum_mul_neg]

theorem conv_below {f g : ArithmeticFunction ℤ} {r t n : ℕ}
    (hf : ∀ i < r, f i = 0) (hg : ∀ i < t, g i = 0)
    (hn : n < r*t) : (f * g) n = 0 := by
  rw [ArithmeticFunction.mul_apply]
  refine Finset.sum_eq_zero fun x hx => ?_
  obtain ⟨h, _⟩ := Nat.mem_divisorsAntidiagonal.mp hx
  by_cases h₁ : x.1 < r
  · rw [hf _ h₁, zero_mul]
  · have h₂ : x.2 < t := by
      by_contra! h'
      exact hn.not_ge (h ▸ Nat.mul_le_mul (le_of_not_gt h₁) h')
    rw [hg _ h₂, mul_zero]

theorem tail_pow_below (Z k : ℕ) :
    ∀ n < (Z+1)^k, ((moebius * overCut Z)^k) n = 0 := by
  induction k with
  | zero =>
      intro n hn
      rw [pow_zero] at hn ⊢
      simp [Nat.eq_zero_of_le_zero (Nat.le_of_lt_succ hn)]
  | succ k ih =>
      intro n hn
      rw [pow_succ] at hn ⊢
      refine conv_below ih (fun i hi => ?_) hn
      apply conv_below (r := 1) (t := Z+1)
      · intro j hj
        simp [Nat.eq_zero_of_le_zero (Nat.le_of_lt_succ hj)]
      · intro j hj
        rw [overCut_apply, ite_eq_right (Nat.not_lt.mpr (Nat.le_of_lt_succ hj))]
      · simpa using hi

theorem cutInverse_point {Z k n : ℕ} (hn : n < (Z+1)^k) :
    (cutInverse Z k * underCut Z) n = (1 : ArithmeticFunction ℤ) n := by
  rw [cutInverse_mul]
  change (1 : ArithmeticFunction ℤ) n - ((moebius * overCut Z)^k) n = _
  rw [tail_pow_below Z k n hn, sub_zero]

theorem cutInverse_rough {Z k p n : ℕ} (hz : 0 < Z)
    (hp : p.Prime) (hpz : Z < p) (hd : p ∣ n) (hn : n < (Z+1)^k) :
    cutInverse Z k n = 0 := by
  induction n using Nat.strong_induction_on with
  | ind n ih =>
    by_cases hn0 : n = 0
    · simp [hn0]
    have hne : n ≠ 1 := by
      rintro rfl
      exact hp.not_dvd_one hd
    have h := cutInverse_point hn
    rw [ArithmeticFunction.mul_apply, ArithmeticFunction.one_apply, ite_eq_right hne,
      Finset.sum_eq_single_of_mem (n,1) (Nat.mem_divisorsAntidiagonal.mpr
        ⟨mul_one n, hn0⟩)] at h
    · simpa [underCut_one hz] using h
    · rintro ⟨i,j⟩ hij hne'
      have he : i*j = n := (Nat.mem_divisorsAntidiagonal.mp hij).1
      change cutInverse Z k i * underCut Z j = 0
      have hpos : 0 < i*j := he.symm ▸ Nat.pos_of_ne_zero hn0
      have hi := Nat.pos_of_mul_pos_right hpos
      have hj := Nat.pos_of_mul_pos_left hpos
      have hj1 : j ≠ 1 := by
        rintro rfl
        rw [mul_one] at he
        exact hne' (by rw [he])
      have hin : i < n := by
        rw [← he]
        exact lt_mul_of_one_lt_right hi (lt_of_le_of_ne hj (Ne.symm hj1))
      rw [← he] at hd
      rcases hp.dvd_mul.mp hd with hpi | hpj
      · rw [ih i hin hpi (hin.trans hn), zero_mul]
      · rw [underCut_above (hpz.trans_le (Nat.le_of_dvd hj hpj)), mul_zero]

theorem cutInverse_recursion (Z k : ℕ) :
    cutInverse Z (k+1) = moebius +
      (cutInverse Z k * moebius) * overCut Z := by
  rw [cutInverse, cutSeries, Finset.sum_range_succ', cutInverse, cutSeries]
  simp_rw [pow_succ]
  rw [← Finset.sum_mul, pow_zero]
  ring

theorem mu_by_free_divisor {Z k p n : ℕ} (hz : 0 < Z)
    (hp : p.Prime) (hpz : Z < p) (hd : p ∣ n) (hn : n < (Z+1)^(k+1)) :
    moebius n = -∑ x ∈ n.divisorsAntidiagonal,
      (cutInverse Z k * moebius) x.1 * (if Z < x.2 then 1 else 0) := by
  have h := cutInverse_rough hz hp hpz hd hn
  rw [cutInverse_recursion, _root_.add_apply, ArithmeticFunction.mul_apply] at h
  exact eq_neg_of_add_eq_zero_left h

theorem cutInverse_pair (Z : ℕ) :
    cutInverse Z 2 * moebius =
      moebius ^ 2 + moebius ^ 3 * overCut Z := by
  have h : cutInverse Z 1 = moebius := by simp [cutInverse, cutSeries]
  rw [show 2 = 1 + 1 from rfl, cutInverse_recursion, h]
  ring

theorem cutInverse_vanish_on_product {Z k p n : ℕ} (hz : 0 < Z)
    (hp : p.Prime) (hpz : Z < p) (hn : n < (Z+1)^k) :
    (cutInverse Z k * moebius) n =
        ∑ x ∈ n.divisorsAntidiagonal, if p ∣ x.1 then 0
          else cutInverse Z k x.1 * moebius x.2 := by
  rw [ArithmeticFunction.mul_apply]
  apply Finset.sum_congr rfl
  intro x hx
  split
  next h =>
    obtain ⟨he, hn0⟩ := Nat.mem_divisorsAntidiagonal.mp hx
    have hle := Nat.le_of_dvd (Nat.pos_of_ne_zero hn0) (show x.1 ∣ n from ⟨x.2, he.symm⟩)
    rw [cutInverse_rough hz hp hpz h (hle.trans_lt hn), zero_mul]
  next => rfl

theorem overCut_multiple {n Z d i : ℕ} (h : Z < i) (h' : d*i = n) :
    d ≤ n / (Z+1) := by
  exact (Nat.le_div_iff_mul_le (Nat.succ_pos Z)).mpr
    ((Nat.mul_le_mul_left d h).trans_eq h')

theorem smooth_first_crossing {g p Z T : ℕ}
    (hg : g < T) (hp : p ≤ Z) (h : T ≤ g*p) :
    T ≤ g*p ∧ g*p ≤ (T-1)*Z :=
  ⟨h, Nat.mul_le_mul (Nat.le_sub_one_of_lt hg) hp⟩

end GoldbachCollab.MajorBridge
end
