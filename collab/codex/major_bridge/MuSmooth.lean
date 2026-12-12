import MuWeights

/-! Control all logarithmic moments of small divisors of a possibly enormous F. -/
open Finset Filter
open scoped Classical
open GoldbachCollab.Moments.A19
noncomputable section
namespace GoldbachCollab.MajorBridge

open ArithmeticFunction (vonMangoldt vonMangoldt_nonneg vonMangoldt_sum)

theorem powers_sum {x y : ℝ} (hx : 0 ≤ x) (hy : 0 ≤ y) (k : ℕ) :
    (x+y)^k ≤ 2^k * (x^k + y^k) := by
  rcases le_total x y with h|h
  · apply (pow_le_pow_left₀ (add_nonneg hx hy) (by linarith : x+y ≤ 2*y) k).trans
    rw [mul_pow]
    exact mul_le_mul_of_nonneg_left (le_add_of_nonneg_left (pow_nonneg hx _)) (by positivity)
  · apply (pow_le_pow_left₀ (add_nonneg hx hy) (by linarith : x+y ≤ 2*x) k).trans
    rw [mul_pow]
    exact mul_le_mul_of_nonneg_left (le_add_of_nonneg_right (pow_nonneg hy _)) (by positivity)

theorem smooth_product (n F : ℕ) (f g : ℕ → ℝ) (hf : ∀ i, 0 ≤ f i) (hg : ∀ j, 0 ≤ g j) :
    (∑ m ∈ smoothDiv F n, ∑ d ∈ m.divisors, f d * g (m/d)) ≤
    (∑ d ∈ smoothDiv F n, f d) * (∑ j ∈ smoothDiv F n, g j) := by
  let code := fun p : (m : ℕ) × ℕ => (p.2,p.1/p.2)
  let S := (smoothDiv F n).sigma Nat.divisors
  have restore (p : (m : ℕ) × ℕ) (h : p ∈ S) :
      (code p).1*(code p).2 = p.1 := Nat.mul_div_cancel' (Nat.dvd_of_mem_divisors (mem_sigma.mp h).2)
  rw [sum_sigma',sum_mul_sum,←sum_product']
  refine sum_le_sum_of_injOn code ?_ ?_ (fun _ _ => le_rfl) (fun _ _ _ => mul_nonneg (hf _) (hg _))
  · rintro ⟨m,d⟩ hm ⟨k,j⟩ hk he
    have h1 : m=k := (restore _ hm).symm.trans
        ((congrArg (fun p : ℕ × ℕ => p.1*p.2) he).trans (restore _ hk))
    have h2 : d=j := congrArg Prod.fst he
    subst k; subst j; rfl
  · intro z hz
    obtain ⟨⟨m,d⟩,h,rfl⟩ := mem_image.mp hz
    obtain ⟨hm,hd⟩ := mem_sigma.mp h
    obtain ⟨hm,hf⟩ := mem_filter.mp hm
    have hd1 := Nat.pos_of_mem_divisors hd
    have hd2 := Nat.dvd_of_mem_divisors hd
    have hd3 := Nat.le_of_dvd (mem_Icc.mp hm).1 hd2
    have hm2 := (mem_Icc.mp hm).2
    exact mem_product.mpr ⟨mem_filter.mpr ⟨mem_Icc.mpr ⟨hd1,hd3.trans hm2⟩,hd2.trans hf⟩,
      mem_filter.mpr ⟨mem_Icc.mpr ⟨Nat.div_pos hd3 hd1,(Nat.div_le_self _ _).trans hm2⟩,
      (Nat.div_dvd_of_dvd hd2).trans hf⟩⟩

theorem log_expand (m j : ℕ) :
    logWt (j+1) m ≤ 2^j * (∑ d ∈ m.divisors, (mangWt j d * logWt 0 (m/d) +
      mangWt 0 d * logWt j (m/d))) := by
  calc
    _ = ∑ d ∈ m.divisors, vonMangoldt d * (Real.log m ^ j / (m:ℝ)) := by
      rw [←sum_mul,vonMangoldt_sum,logWt,pow_succ',mul_div_assoc]
    _ ≤ _ := by
      rw [mul_sum]
      refine sum_le_sum fun d hd => ?_
      have hdv := Nat.dvd_of_mem_divisors hd
      have hd0 := Nat.pos_of_mem_divisors hd
      have hm0 := Nat.pos_of_mem_divisors (Nat.mem_divisors_self _ (Nat.ne_zero_of_mem_divisors hd))
      have hq := Nat.div_pos (Nat.le_of_dvd hm0 hdv) hd0
      have he : (d:ℝ) * ((m/d:ℕ):ℝ) = m := by exact_mod_cast Nat.mul_div_cancel' hdv
      have eq : Real.log (m:ℝ) = Real.log (d:ℝ) + Real.log ((m/d:ℕ):ℝ) := by
        rw [← Real.log_mul (by positivity) (by positivity),he]
      have h := powers_sum (log_nonneg_nat d) (log_nonneg_nat (m/d)) j
      rw [←eq] at h
      apply (mul_le_mul_of_nonneg_left (div_le_div_of_nonneg_right h
        (Nat.cast_nonneg m)) (vonMangoldt_nonneg (n:=d))).trans
      unfold mangWt logWt
      apply le_of_eq
      simp only [mul_assoc,div_mul_div_comm,he]
      ring

theorem smooth_harm {n : ℕ} (hn : 1 ≤ n) (F : ℕ) :
    (∑ d ∈ smoothDiv F n, logWt 0 d) ≤ L n := by
  simp only [logWt,pow_zero,one_div]
  exact (sum_le_sum_of_subset_of_nonneg (filter_subset ..) (fun _ _ _ => by positivity)).trans
    (harmonic_le_L hn le_rfl)

theorem smooth_moment (j : ℕ) :
    ∃ C : ℝ, 0 ≤ C ∧ ∀ n F : ℕ, 1 ≤ n → 0 < F → Real.log F ≤ 5 * L n^2 →
    (∑ d ∈ smoothDiv F n, logWt j d) ≤ C * L n * (scale n ^ 2)^j := by
  induction j with
  | zero =>
    exact ⟨1,zero_le_one,fun n F hn _ _ => by simpa only [one_mul,pow_zero,mul_one] using smooth_harm hn F⟩
  | succ j ih =>
    obtain ⟨A,hA,ha⟩ := ih
    obtain ⟨B,hB,hb⟩ := mang_moment j
    obtain ⟨C,hC,hc⟩ := mang_moment 0
    refine ⟨2^j * (B+C*A),by positivity,fun n F hn hf hh => ?_⟩
    have hl := zero_le_one.trans (one_L n)
    have hs := scale_one n
    have hsq : 1 ≤ scale n ^ 2 := one_le_pow₀ hs
    apply (sum_le_sum (fun m _ => log_expand m j)).trans
    rw [←mul_sum,show 2^j * (B + C * A) * L n * (scale n ^ 2) ^ (j+1) =
      2^j * ((B * scale n ^ 2 * L n) * (scale n^2)^j +
        (C * scale n ^ 2) * (A * L n * (scale n ^ 2)^j)) by rw [pow_succ]; ring]
    apply mul_le_mul_of_nonneg_left _ (by positivity)
    simp only [sum_add_distrib]
    apply add_le_add
    · apply (smooth_product n F (mangWt j) (logWt 0) (mangWt_nonneg _) (logWt_nonneg _)).trans
      apply (mul_le_mul (hb _ _ hf hh) (smooth_harm hn F)
        (sum_nonneg (fun _ _ => logWt_nonneg ..)) (by positivity)).trans
      exact le_mul_of_one_le_right (by positivity) (one_le_pow₀ hsq)
    · apply (smooth_product n F (mangWt 0) (logWt j) (mangWt_nonneg _) (logWt_nonneg _)).trans
      exact mul_le_mul (hc _ _ hf hh) (ha _ _ hn hf hh)
        (sum_nonneg (fun _ _ => logWt_nonneg ..)) (by positivity)

#print axioms smooth_moment

end GoldbachCollab.MajorBridge
end
