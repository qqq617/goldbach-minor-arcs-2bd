import MarkedGrid

/-! Note 313. Total square of the centered samples at the original open cutoffs. -/
noncomputable section
open GoldbachB13Mid GoldbachCollab.Moments.A19 Finset Filter
open scoped Classical
namespace GoldbachCollab.MajorBridge


theorem shortRight_linear {A n : ℕ} (hn : n < A) :
    ‖shortRight A n‖ ≤ L A * tau (A-n) := by
  have hm := Nat.sub_pos_of_lt hn
  let S := (primes A).filter fun b => b ∣ A-n
  have hs : S ⊆ (A-n).divisors := fun _ h =>
    Nat.mem_divisors.mpr ⟨(mem_filter.mp h).2, hm.ne'⟩
  have hb : (∑ b ∈ S, ArithmeticFunction.vonMangoldt b) ≤ L A := by
    calc
      _ ≤ ∑ b ∈ (A-n).divisors, ArithmeticFunction.vonMangoldt b :=
        sum_le_sum_of_subset_of_nonneg hs (fun _ _ _ => ArithmeticFunction.vonMangoldt_nonneg)
      _ ≤ _ := by
        rw [ArithmeticFunction.vonMangoldt_sum]
        exact (Real.log_le_log (by positivity)
          (show ((A-n:ℕ):ℝ) ≤ (A:ℝ)+2 from
            (Nat.cast_le.mpr (Nat.sub_le A n)).trans (by linarith))).trans
          (le_add_of_nonneg_left zero_le_one)
  unfold shortRight
  refine (norm_sum_le _ _).trans (le_trans ?_ (mul_le_mul_of_nonneg_right hb (tau_nonneg _)))
  rw [sum_mul]
  refine sum_le_sum fun b h => ?_
  obtain ⟨hp,hd⟩ := mem_filter.mp h
  have hp1 := (mem_filter.mp hp).2.1
  have hv := Nat.div_dvd_of_dvd hd
  rw [norm_mul,Complex.norm_real,Real.norm_eq_abs,
    abs_of_nonneg (Real.log_nonneg (by exact_mod_cast hp1.pos)),
    ArithmeticFunction.vonMangoldt_apply_prime hp1]
  exact mul_le_mul_of_nonneg_left
    ((shortPrefix_bound A (Nat.pos_of_dvd_of_pos hv hm)).trans (tau_dvd hv hm))
    (Real.log_nonneg (by exact_mod_cast hp1.pos))

theorem grid_tau_sq {A : ℕ} (hA : 1 ≤ A) :
    (∑ m ∈ Icc 1 A, tau m ^ 2) ≤ A * L A ^ 4 := by
  calc
    _ ≤ ∑ m ∈ Icc 1 A, (A:ℝ) * (tau m ^ 2 / m) := by
      refine sum_le_sum fun m hm => ?_
      have hp : (0:ℝ) < m := by exact_mod_cast (mem_Icc.mp hm).1
      rw [← mul_div_assoc,le_div_iff₀ hp,mul_comm]
      exact mul_le_mul_of_nonneg_right (Nat.cast_le.mpr (mem_Icc.mp hm).2) (sq_nonneg _)
    _ ≤ _ := by
      rw [← mul_sum]
      exact mul_le_mul_of_nonneg_left (tau_harm hA 2) (Nat.cast_nonneg _)

theorem grid_tau_pair {A : ℕ} (hA : 1 ≤ A) :
    (∑ n ∈ Ioo (edge A) (A-edge A), (tau (A-n)^2 + tau n^2)) ≤ 2 * (A:ℝ) * L A^4 := by
  let I := Ioo (edge A) (A-edge A)
  have hr (n : ℕ) (hn : n ∈ I) : 0 < n ∧ n < A := by
    obtain ⟨hn1,hn2⟩ := mem_Ioo.mp hn
    omega
  have h : ∑ n ∈ I, tau (A-n)^2 ≤ ∑ n ∈ Icc 1 A, tau n^2 := by
    refine sum_le_sum_of_injOn (fun n => A-n) ?_ ?_ (fun _ _ => le_rfl) (fun _ _ _ => sq_nonneg _)
    · intro i hi j hj he
      have h1 := hr _ hi
      have h2 := hr _ hj
      change A-i = A-j at he
      omega
    · intro x hx
      obtain ⟨n,hn,rfl⟩ := mem_image.mp hx
      have h' := hr _ hn
      exact mem_Icc.mpr ⟨by omega, Nat.sub_le ..⟩
  have hs : I ⊆ Icc 1 A := fun n hn => mem_Icc.mpr ⟨(hr n hn).1, (hr n hn).2.le⟩
  rw [sum_add_distrib,mul_assoc,two_mul]
  exact add_le_add (h.trans (grid_tau_sq hA))
    ((sum_le_sum_of_subset_of_nonneg hs (fun _ _ _ => sq_nonneg _)).trans (grid_tau_sq hA))

theorem right_total_sq {A : ℕ} (hA : 1 ≤ A)
    (hmean : ∀ n : ℕ, n ≤ A → ‖meanRight A n‖ ≤ tau n * L A^3 * eta 2 A) :
    (∑ n ∈ Ioo (edge A) (A-edge A), ‖centeredRight A n‖^2) ≤ 4 * A * L A ^ 6 := by
  have hl := zero_lt_one.trans_le (one_L A)
  calc
    _ ≤ ∑ n ∈ Ioo (edge A) (A-edge A), 2 * L A^2 * (tau (A-n)^2 + tau n^2) := by
      refine sum_le_sum fun n hn => ?_
      have h0 := (Nat.zero_le _).trans_lt (mem_Ioo.mp hn).1
      have hnA := (mem_Ioo.mp hn).2.trans_le (Nat.sub_le ..)
      have hm := hmean n hnA.le
      rw [show tau n * L A^3 * eta 2 A = L A * tau n from by unfold eta; field_simp] at hm
      refine (norm_sq_pair (centeredRight A n) (shortRight A n)).trans ?_
      rw [show shortRight A n - centeredRight A n = meanRight A n from by
        rw [shortRight_centered h0 hnA,add_sub_cancel_left]]
      apply (add_le_add
        (mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (norm_nonneg _) (shortRight_linear hnA) 2)
          (by norm_num : (0:ℝ) ≤ 2))
        (mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (norm_nonneg _) hm 2)
          (by norm_num : (0:ℝ) ≤ 2))).trans_eq
      ring
    _ ≤ _ := by
      rw [← mul_sum]
      exact (mul_le_mul_of_nonneg_left (grid_tau_pair hA) (by positivity)).trans_eq (by ring)

theorem sampleSquare_reindex {A : ℕ} {S : Finset ℕ} (hS : ∀ p ∈ S, p.Prime) :
    (∑ m ∈ Icc 1 A, sampleSquare A S m) =
      ∑ n ∈ Ioo (edge A) (A-edge A), ((S.filter (· ∣ n)).card:ℝ) * ‖centeredRight A n‖^2 := by
  unfold sampleSquare
  have hc (n : ℕ) : ((S.filter (· ∣ n)).card:ℝ) * ‖centeredRight A n‖^2 =
      ∑ p ∈ S, if p ∣ n then ‖centeredRight A n‖^2 else 0 := by
    rw [← sum_filter,sum_const,nsmul_eq_mul]
  simp_rw [hc]
  rw [sum_comm,sum_comm (s := Ioo (edge A) (A-edge A))]
  refine sum_congr rfl fun p hp => ?_
  rw [← sum_filter]
  apply Complex.ofReal_injective
  rw [Complex.ofReal_sum,Complex.ofReal_sum,
    mark_dilate (hS p hp).pos (fun n => ((‖centeredRight A n‖^2:ℝ):ℂ))]
  refine sum_congr rfl fun m _ => ?_
  unfold rightSample
  split <;> simp

theorem sampleSquare_bound {A : ℕ} (hA : 1 ≤ A)
    (hmean : ∀ n : ℕ, n ≤ A → ‖meanRight A n‖ ≤ tau n * L A^3 * eta 2 A)
    {S : Finset ℕ} (hS : ∀ p ∈ S, p.Prime) :
    (∑ m ∈ Icc 1 A, sampleSquare A S m) ≤ 8 * A * L A ^ 7 := by
  have hl := zero_lt_one.trans_le (one_L A)
  rw [sampleSquare_reindex hS]
  calc
    _ ≤ ∑ n ∈ Ioo (edge A) (A-edge A), (2 * L A) * ‖centeredRight A n‖^2 := by
      refine sum_le_sum fun n hn => mul_le_mul_of_nonneg_right ?_ (sq_nonneg _)
      have h0 := (Nat.zero_le _).trans_lt (mem_Ioo.mp hn).1
      have hnA := (mem_Ioo.mp hn).2.trans_le (Nat.sub_le ..)
      have hs : S.filter (· ∣ n) ⊆ n.primeFactors := fun p hp => Nat.mem_primeFactors.mpr
        ⟨hS p (mem_filter.mp hp).1, (mem_filter.mp hp).2, h0.ne'⟩
      exact (Nat.cast_le.mpr ((card_le_card hs).trans (card_primes h0 hnA.le))).trans
        (mark_log_card_bound hA)
    _ ≤ _ := by
      rw [← mul_sum]
      exact (mul_le_mul_of_nonneg_left (right_total_sq hA hmean)
        (by positivity)).trans_eq (by ring)

end GoldbachCollab.MajorBridge
end
