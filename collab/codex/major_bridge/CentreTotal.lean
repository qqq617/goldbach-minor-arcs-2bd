import CentreModel

/-! Combine the finite row estimates before admitting any analytic input. -/
open Finset Filter
open scoped Classical
open GoldbachCollab.Moments.A19
noncomputable section
namespace GoldbachCollab.MajorBridge

theorem mass_le {n : ℕ} {f g : ℕ → ℕ → ℕ → ℝ}
    (h : ∀ v ∈ Icc 1 n, ∀ a ∈ slice n v, ∀ b ∈ slice n v, f v a b ≤ g v a b) :
    mass n f ≤ mass n g := by
  refine sum_le_sum fun v hv => mul_le_mul_of_nonneg_left ?_ (Nat.cast_nonneg _)
  exact sum_le_sum fun b hb => sum_le_sum fun a ha => h v hv a ha b hb

theorem mass_add (n : ℕ) (f g : ℕ → ℕ → ℕ → ℝ) :
    mass n (fun v a b => f v a b + g v a b) = mass n f + mass n g := by
  simp only [mass,sum_add_distrib,mul_add]

theorem mass_scale (n : ℕ) (c : ℝ) (f : ℕ → ℕ → ℕ → ℝ) :
    mass n (fun v a b => c * f v a b) = c * mass n f := by
  unfold mass
  simp only [← mul_sum]
  rw [mul_sum]
  exact sum_congr rfl fun _ _ => mul_left_comm ..

theorem model_total {J n : ℕ} (hn : 1 ≤ n) (h : LocalAvg J n)
    {T : ℝ} (ht : 1 ≤ T) (hd : ∀ m ≤ n, tau m ≤ T) :
    mass n (fun v a b => P n a * P n b * model n a b v) ≤
    eta J n * (2 * (n:ℝ)^2 * L n^32) +
    T^4 * L n * (2 * (n:ℝ)^2 * T^3 * L n / Z n) := by
  have hm := mass_le (n:=n)
    (f:=fun v a b => P n a * P n b * model n a b v)
    (g:=fun v a b => eta J n * (weight n v a * weight n v b) + T^4 * L n * badWeight n v a b)
    (fun _ _ _ ha _ hb => model_bound hn h ha hb ht hd)
  apply hm.trans
  rw [mass_add n (fun v a b => eta J n * (weight n v a * weight n v b))
    (fun v a b => T^4 * L n * badWeight n v a b),
    mass_scale n (eta J n) (fun v a b => weight n v a * weight n v b),
    mass_scale n (T^4 * L n) (badWeight n)]
  exact add_le_add (mul_le_mul_of_nonneg_left (regular_mass hn) (eta_nonneg J _))
    (mul_le_mul_of_nonneg_left (bad_mass hn ht hd)
      (mul_nonneg (by positivity) (zero_le_one.trans (one_L n))))

theorem aa_sum_le {n : ℕ} {f : ℕ → ℝ} {R : ℝ} (hR : 0 ≤ R)
    (hf : ∀ i ∈ aa n, f i ≤ R) : (∑ i ∈ aa n, f i) ≤ X n * R := by
  apply (sum_le_sum hf).trans
  rw [sum_const,nsmul_eq_mul,aa,Nat.card_Ioc]
  exact mul_le_mul_of_nonneg_right (Nat.cast_le.mpr (Nat.sub_le ..)) hR

theorem gram_total {n : ℕ} (hn : 1 ≤ n) {T : ℝ} (ht : 1 ≤ T) (hd : ∀ m ≤ n, tau m ≤ T) :
    mass n (fun v a b => P n a * P n b * (P n (n-a*v)*P n (n-b*v) - model n a b v))
      ≤ (X n:ℝ)^2 * T^2 * n * (U n:ℝ)^5 := by
  have ht0 := zero_le_one.trans ht
  rw [swap_mass, show (X n:ℝ)^2 * T^2 * n * (U n:ℝ)^5 =
    X n * (X n * (T^2 * ((n:ℝ) * (U n:ℝ)^5))) by ring]
  refine aa_sum_le (by positivity) fun a ha => aa_sum_le (by positivity) fun b hb => ?_
  calc
    _ = P n a * P n b * gram n a b := by
      unfold gram
      rw [mul_sum]
      exact sum_congr rfl fun _ _ => mul_left_comm ..
    _ ≤ _ := by
      apply (le_abs_self _).trans
      rw [abs_mul,abs_mul,sq]
      exact mul_le_mul (mul_le_mul ((P_le (aa_pos ha) n).trans (hd _ (aa_bound hn ha)))
        ((P_le (aa_pos hb) n).trans (hd _ (aa_bound hn hb))) (abs_nonneg _) ht0)
        (gram_error ..) (abs_nonneg _) (by positivity)

theorem moment_bound {J n : ℕ} (hn : 1 ≤ n) (h : LocalAvg J n)
    {T : ℝ} (ht : 1 ≤ T) (hd : ∀ m ≤ n, tau m ≤ T) :
    secondMoment n ≤
      (X n:ℝ)^2 * T^2 * n * (U n:ℝ)^5 +
      (eta J n * (2 * (n:ℝ)^2 * L n^32) +
      T^4 * L n * (2 * (n:ℝ)^2 * T^3 * L n / Z n)) := by
  rw [expand_moment]
  apply le_trans _ (add_le_add (gram_total hn ht hd) (model_total hn h ht hd))
  rw [←mass_add]
  exact mass_le (fun _ _ _ _ _ _ => le_of_eq (by ring))

#print axioms moment_bound

end GoldbachCollab.MajorBridge
end
