import A19ExactSplit
import MuBasic
import Mathlib.NumberTheory.Harmonic.Bounds
import Mathlib.Data.Nat.ModEq
import Mathlib.Data.Nat.Squarefree

/-! Real short divisor sums and the coprime estimate derived later in MuHarmonic. -/
open Finset Filter
open scoped Classical
open GoldbachCollab.Moments.A19
noncomputable section
namespace GoldbachCollab.MajorBridge

def P (n x : ℕ) : ℝ := ∑ d ∈ Icc 1 (U n) with d ∣ x, mob d
def tau (x : ℕ) : ℝ := (x.divisors.card : ℝ)
def aa (n : ℕ) := Ioc (U n) (X n)
def win (n a v : ℕ) : Prop := U n < v ∧ a*v ∈ Ioo (edge n) (n-edge n)
def band (n a b : ℕ) := (Icc 1 n).filter (fun v => win n a v ∧ win n b v)
def den (n a e g : ℕ) :=
  (Icc 1 (U n / g)).filter (fun h => Nat.Coprime h (a*e))
def avg (n a e g : ℕ) : ℝ := ∑ h ∈ den n a e g, mob h / h
def eta (J n : ℕ) : ℝ := (L n ^ J)⁻¹
def HarmonicMuAt (J : ℕ) : Prop :=
  ∀ᶠ n : ℕ in atTop, ∀ D y : ℕ, 1 ≤ D → D ≤ n → (n:ℝ)^(1/40:ℝ) ≤ y → y ≤ n →
    |∑ h ∈ Icc 1 y with h.Coprime D, mob h / h| ≤ eta J n
def HarmonicMu : Prop := HarmonicMuAt 48

theorem tau_nonneg (x : ℕ) : 0 ≤ tau x := Nat.cast_nonneg _

theorem harmonic_le_L {m n : ℕ} (hm : 1 ≤ m) (hle : m ≤ n) :
    (∑ j ∈ Icc 1 m, (j:ℝ)⁻¹) ≤ L n := by
  have h := harmonic_le_one_add_log m
  rw [harmonic_eq_sum_Icc] at h
  push_cast at h
  exact h.trans (add_le_add le_rfl (Real.log_le_log (by exact_mod_cast hm)
    ((Nat.cast_le.mpr hle).trans (by linarith))))

theorem P_le {x : ℕ} (hx : 0 < x) (n : ℕ) : |P n x| ≤ tau x := by
  have sub : ((Icc 1 (U n)).filter (· ∣ x)) ⊆ x.divisors :=
    fun _ h => Nat.mem_divisors.mpr ⟨(mem_filter.mp h).2,hx.ne'⟩
  exact (abs_sum_le_sum_abs ..).trans ((sum_le_sum (fun d _ => mob_le d)).trans (by
    simp only [sum_const,nsmul_eq_mul,mul_one]
    exact Nat.cast_le.mpr (card_le_card sub)))

theorem win_lt {n a v : ℕ} (h : win n a v) : a*v < n :=
  (mem_Ioo.mp h.2).2.trans_le (Nat.sub_le ..)

theorem win_le {n a v : ℕ} (h : win n a v) : a*v ≤ n := (win_lt h).le

theorem aa_pos {n a : ℕ} (ha : a ∈ aa n) : 0 < a := (Nat.zero_le _).trans_lt (mem_Ioc.mp ha).1

theorem aa_le {n a : ℕ} (ha : a ∈ aa n) : (a:ℝ) ≤ (n:ℝ)^(1/4:ℝ) :=
  (Nat.cast_le.mpr (mem_Ioc.mp ha).2).trans (Nat.floor_le (by positivity))

theorem aa_bound {n a : ℕ} (hn : 1 ≤ n) (ha : a ∈ aa n) : a ≤ n := by
  exact_mod_cast (aa_le ha).trans ((Real.rpow_le_rpow_of_exponent_le
    (by exact_mod_cast hn : (1:ℝ) ≤ n) (by norm_num : (1:ℝ)/4 ≤ 1)).trans_eq (Real.rpow_one _))

theorem prefix_cast (n x : ℕ) : (P n x : ℂ) = muPrefix n x := by
  simp [P,mob,muPrefix]

end GoldbachCollab.MajorBridge
end
