import CentreDefs

/-! Elementary divisor moments with explicit logarithmic exponents. -/
open Finset Filter
open scoped Classical
open GoldbachCollab.Moments.A19
noncomputable section
namespace GoldbachCollab.MajorBridge

theorem tau_mul {a b : ℕ} (ha : 0 < a) (hb : 0 < b) :
    tau (a*b) ≤ tau a * tau b := by
  let S := a.divisors ×ˢ b.divisors
  have hs : (a*b).divisors ⊆ S.image (fun p => p.1*p.2) := by
    intro k hk
    obtain ⟨u,v,h1,h2,he⟩ := exists_dvd_and_dvd_of_dvd_mul (Nat.dvd_of_mem_divisors hk)
    exact mem_image.mpr ⟨(u,v),mem_product.mpr ⟨Nat.mem_divisors.mpr ⟨h1,ha.ne'⟩,
      Nat.mem_divisors.mpr ⟨h2,hb.ne'⟩⟩,by simpa only [eq_comm] using he⟩
  have h := (card_le_card hs).trans card_image_le
  unfold S at h
  rw [card_product] at h
  unfold tau
  exact_mod_cast h

theorem tau_dvd {d m : ℕ} (hd : d ∣ m) (hm : 0 < m) : tau d ≤ tau m := by
  apply Nat.cast_le.mpr
  exact card_le_card (fun _ hk => Nat.mem_divisors.mpr ⟨(Nat.dvd_of_mem_divisors hk).trans hd,hm.ne'⟩)

theorem divisor_sum_upper (n : ℕ) (f : ℕ → ℕ → ℝ)
    (hf : ∀ a b, 0 ≤ f a b) :
    (∑ m ∈ Icc 1 n, ∑ d ∈ m.divisors, f d (m/d)) ≤
      ∑ a ∈ Icc 1 n, ∑ b ∈ Icc 1 n, f a b := by
  let code := fun p : (m : ℕ) × ℕ => (p.2,p.1/p.2)
  let S := (Icc 1 n).sigma Nat.divisors
  have restore (p : (m : ℕ) × ℕ) (h : p ∈ S) :
      (code p).1*(code p).2 = p.1 := Nat.mul_div_cancel' (Nat.dvd_of_mem_divisors (mem_sigma.mp h).2)
  rw [Finset.sum_sigma',← Finset.sum_product']
  refine Finset.sum_le_sum_of_injOn code ?_ ?_ (fun _ _ => le_rfl) (fun _ _ _ => hf _ _)
  · rintro ⟨m,d⟩ hm ⟨k,j⟩ hk he
    have h1 : m=k := (restore _ hm).symm.trans
        ((congrArg (fun p : ℕ × ℕ => p.1*p.2) he).trans (restore _ hk))
    have h2 : d=j := congrArg Prod.fst he
    subst k; subst j; rfl
  · intro z hz
    obtain ⟨⟨m,d⟩,h,rfl⟩ := mem_image.mp hz
    obtain ⟨hm,hd⟩ := mem_sigma.mp h
    have hd1 : 0 < d := Nat.pos_of_mem_divisors hd
    have hd2 : d ≤ m := Nat.le_of_dvd (mem_Icc.mp hm).1 (Nat.dvd_of_mem_divisors hd)
    have hm2 : m ≤ n := (mem_Icc.mp hm).2
    exact mem_product.mpr ⟨mem_Icc.mpr ⟨hd1,hd2.trans hm2⟩,
      mem_Icc.mpr ⟨Nat.div_pos hd2 hd1,(Nat.div_le_self _ _).trans hm2⟩⟩

theorem tau_harm {n : ℕ} (hn : 1 ≤ n) (k : ℕ) :
    (∑ m ∈ Icc 1 n, tau m ^ k / m) ≤ L n ^ (2^k : ℕ) := by
  induction k with
  | zero =>
    simpa [one_div] using harmonic_le_L hn le_rfl
  | succ k ih =>
    let f := fun d : ℕ => tau d ^ k / (d:ℝ)
    have hf (d) : 0 ≤ f d := div_nonneg (pow_nonneg (tau_nonneg _) k) (Nat.cast_nonneg _)
    calc
      _ ≤ ∑ m ∈ Icc 1 n, ∑ d ∈ m.divisors, f d * f (m/d) := by
        refine sum_le_sum fun m hm => ?_
        have hm0 := (mem_Icc.mp hm).1
        rw [show tau m ^ (k+1) / m = ∑ _ ∈ m.divisors, tau m ^ k / (m:ℝ) by
          rw [sum_const,nsmul_eq_mul,pow_succ]; unfold tau; ring]
        refine sum_le_sum fun d hd => ?_
        have hd1 := Nat.pos_of_mem_divisors hd
        have hd2 := Nat.dvd_of_mem_divisors hd
        have hq := Nat.div_pos (Nat.le_of_dvd hm0 hd2) hd1
        have hdiv := tau_mul hd1 hq
        rw [Nat.mul_div_cancel' hd2] at hdiv
        unfold f
        rw [div_mul_div_comm, ← Nat.cast_mul, Nat.mul_div_cancel' hd2, ← mul_pow]
        exact div_le_div_of_nonneg_right (pow_le_pow_left₀ (tau_nonneg _) hdiv k) (Nat.cast_nonneg _)
      _ ≤ ∑ a ∈ Icc 1 n, ∑ b ∈ Icc 1 n, f a * f b :=
        divisor_sum_upper n (fun a b => f a * f b) (fun a b => mul_nonneg (hf a) (hf b))
      _ = (∑ a ∈ Icc 1 n, f a)^2 := by rw [sq, sum_mul_sum]
      _ ≤ _ := by
        rw [pow_succ (2:ℕ),pow_mul]
        exact pow_le_pow_left₀ (sum_nonneg (fun d _ => hf d)) ih _

theorem tau_fifth {n : ℕ} (hn : 1 ≤ n) :
    (∑ m ∈ Icc 1 n, tau m ^ 5) ≤ n * L n ^ 32 := by
  calc
    _ ≤ ∑ m ∈ Icc 1 n, (n:ℝ) * (tau m ^ 5 / m) := by
      refine sum_le_sum fun m hm => ?_
      have hp : (0:ℝ) < m := by exact_mod_cast (mem_Icc.mp hm).1
      rw [← mul_div_assoc,le_div_iff₀ hp,mul_comm]
      exact mul_le_mul_of_nonneg_right (Nat.cast_le.mpr (mem_Icc.mp hm).2)
        (pow_nonneg (tau_nonneg _) _)
    _ ≤ _ := by rw [← mul_sum]; exact mul_le_mul_of_nonneg_left (tau_harm hn 5) (by positivity)

#print axioms tau_fifth

end GoldbachCollab.MajorBridge
end
