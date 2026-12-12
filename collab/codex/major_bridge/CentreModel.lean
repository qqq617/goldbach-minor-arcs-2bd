import CentreBad
import CentreGram
import CentreCauchy

/-! Bound the projected pair using the small and large gcd ranges. -/
open Finset Filter
open scoped Classical
open GoldbachCollab.Moments.A19
noncomputable section
namespace GoldbachCollab.MajorBridge

def LocalAvg (J n : ℕ) : Prop :=
  ∀ a ∈ aa n, ∀ e ∈ Icc 1 (U n), ∀ g ∈ gcds n a e, g ≤ Z n → |avg n a e g| ≤ eta J n

theorem U_bound {n : ℕ} (hn : 1 ≤ n) : U n ≤ n := by
  have hn' : (1:ℝ) ≤ n := by exact_mod_cast hn
  exact_mod_cast (show (U n : ℝ) ≤ (n:ℝ)^(1/16:ℝ) from Nat.floor_le (by positivity)).trans
    ((Real.rpow_le_rpow_of_exponent_le hn' (by norm_num : (1:ℝ)/16 ≤ 1)).trans_eq (Real.rpow_one _))

theorem avg_bound {n : ℕ} (hn : 1 ≤ n) (a e g : ℕ) : |avg n a e g| ≤ L n := by
  apply le_trans _ (harmonic_le_L hn le_rfl)
  have hsub : den n a e g ⊆ Icc 1 n := fun _ h =>
    Icc_subset_Icc_right ((Nat.div_le_self ..).trans (U_bound hn)) (mem_filter.mp h).1
  apply (abs_sum_le_sum_abs ..).trans
  apply le_trans _ (sum_le_sum_of_subset_of_nonneg hsub (fun _ _ _ => by positivity))
  refine sum_le_sum fun h _ => ?_
  rw [abs_div,abs_of_nonneg (Nat.cast_nonneg (α:=ℝ) h), ← one_div]
  exact div_le_div_of_nonneg_right (mob_le _) (Nat.cast_nonneg _)

theorem divsum_bound {x : ℕ} (hx : 0 < x) {S : Finset ℕ} {f : ℕ → ℝ} {R : ℝ}
    (hR : 0 ≤ R) (hf : ∀ i ∈ S, i ∣ x → |f i| ≤ R) :
    |∑ i ∈ S with i ∣ x, mob i * f i| ≤ tau x * R := by
  have hs : (S.filter (· ∣ x)) ⊆ x.divisors := fun _ h =>
    Nat.mem_divisors.mpr ⟨(mem_filter.mp h).2,hx.ne'⟩
  apply (abs_sum_le_sum_abs ..).trans
  calc
    _ ≤ ∑ i ∈ S with i ∣ x, R := by
      refine sum_le_sum fun i hi => ?_
      rw [abs_mul]
      exact (mul_le_mul (mob_le i) (hf i (mem_filter.mp hi).1 (mem_filter.mp hi).2)
        (abs_nonneg _) zero_le_one).trans_eq (one_mul R)
    _ ≤ _ := by
      rw [sum_const,nsmul_eq_mul]
      exact mul_le_mul_of_nonneg_right (Nat.cast_le.mpr (card_le_card hs)) hR

def allowance (J n v a b : ℕ) := eta J n + L n * badWeight n v a b

theorem eta_nonneg (J n : ℕ) : 0 ≤ eta J n := inv_nonneg.mpr (pow_nonneg (zero_le_one.trans (one_L n)) _)
theorem bad_nonneg (n v a b : ℕ) : 0 ≤ badWeight n v a b := by
  unfold badWeight
  split <;> norm_num

theorem allowance_nonneg (J n v a b : ℕ) : 0 ≤ allowance J n v a b :=
  add_nonneg (eta_nonneg J n) (mul_nonneg (zero_le_one.trans (one_L n)) (bad_nonneg ..))

theorem project_bound {J n v a b e : ℕ} (hn : 1 ≤ n) (h : LocalAvg J n)
    (ha : a ∈ slice n v) (hb : b ∈ slice n v) (he : e ∈ Icc 1 (U n)) (hed : e ∣ n-b*v) :
    |projected n a e (n-a*v)| ≤ tau (n-a*v) * allowance J n v a b := by
  have hw := (mem_filter.mp ha).2
  refine divsum_bound (Nat.sub_pos_of_lt (win_lt hw)) (allowance_nonneg ..) fun g hg hd => ?_
  by_cases hz : g ≤ Z n
  · exact (h a (mem_filter.mp ha).1 e he g hg hz).trans
      (le_add_of_nonneg_right (mul_nonneg (zero_le_one.trans (one_L n)) (bad_nonneg ..)))
  have hg' : g ∣ a*(n-b*v) := dvd_trans (mem_filter.mp hg).2 (Nat.mul_dvd_mul_left a hed)
  have hgd : g ∣ n*(n-b*v) := by
    have hi : (n-a*v)*(n-b*v) + a*v*(n-b*v) = n*(n-b*v) := by
      rw [← add_mul,Nat.sub_add_cancel (win_le hw)]
    rw [← hi]
    exact dvd_add (dvd_mul_of_dvd_left hd _) (by rw [mul_right_comm]; exact dvd_mul_of_dvd_left hg' _)
  have hbad : bad n v a b := ⟨g,Nat.mem_divisors.mpr ⟨hgd,
    Nat.mul_ne_zero (Nat.ne_of_gt hn) (Nat.sub_pos_of_lt (win_lt (mem_filter.mp hb).2)).ne'⟩,
    lt_of_not_ge hz,hd⟩
  unfold allowance badWeight
  rw [ite_eq_left hbad,mul_one]
  exact (avg_bound hn a e g).trans (le_add_of_nonneg_left (eta_nonneg J n))

theorem model_bound {J n v a b : ℕ} (hn : 1 ≤ n) (h : LocalAvg J n)
    (ha : a ∈ slice n v) (hb : b ∈ slice n v) {T : ℝ} (ht : 1 ≤ T)
    (hd : ∀ m ≤ n, tau m ≤ T) :
    P n a * P n b * model n a b v ≤
    eta J n * (weight n v a * weight n v b) + T^4 * L n * badWeight n v a b := by
  have ht0 := zero_le_one.trans ht
  have hp := (mem_filter.mp ha).1
  have hq := (mem_filter.mp hb).1
  have hw : weight n v a * weight n v b ≤ T^4 := by
    have h1 (i : ℕ) (hi : i ∈ aa n) : weight n v i ≤ T^2 := by
      rw [sq]
      exact mul_le_mul (hd i (aa_bound hn hi)) (hd _ (Nat.sub_le ..)) (tau_nonneg _) ht0
    rw [show T^4 = T^2*T^2 by ring]
    exact mul_le_mul (h1 a hp) (h1 b hq) (mul_nonneg (tau_nonneg _) (tau_nonneg _)) (sq_nonneg _)
  have hmod : |model n a b v| ≤ tau (n-b*v) * (tau (n-a*v) * allowance J n v a b) :=
    divsum_bound (Nat.sub_pos_of_lt (win_lt (mem_filter.mp hb).2))
      (mul_nonneg (tau_nonneg _) (allowance_nonneg ..)) (fun _ => project_bound hn h ha hb)
  apply (le_abs_self _).trans
  rw [abs_mul,abs_mul]
  apply (mul_le_mul (mul_le_mul (P_le (aa_pos hp) n) (P_le (aa_pos hq) n)
    (abs_nonneg _) (tau_nonneg _)) hmod (abs_nonneg _) (mul_nonneg (tau_nonneg _) (tau_nonneg _))).trans
  calc
    _ = eta J n * (weight n v a * weight n v b) +
          (weight n v a * weight n v b) * L n * badWeight n v a b := by
      unfold weight allowance
      ring
    _ ≤ _ := add_le_add le_rfl (mul_le_mul_of_nonneg_right
      (mul_le_mul_of_nonneg_right hw (zero_le_one.trans (one_L n))) (bad_nonneg ..))

end GoldbachCollab.MajorBridge
end
