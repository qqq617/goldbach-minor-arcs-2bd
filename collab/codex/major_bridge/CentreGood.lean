import CentreMoment

/-! Exchange the product variable exactly, and sum the ordinary divisor weights. -/
open Finset Filter
open scoped Classical
open GoldbachCollab.Moments.A19
noncomputable section
namespace GoldbachCollab.MajorBridge

def slice (n v : ℕ) := (aa n).filter (fun a => win n a v)
def weight (n v a : ℕ) := tau a * tau (n-a*v)
def mass (n : ℕ) (f : ℕ → ℕ → ℕ → ℝ) :=
  ∑ v ∈ Icc 1 n, (v:ℝ) * (∑ b ∈ slice n v, ∑ a ∈ slice n v, f v a b)

theorem product_sum {R : Type*} [AddCommMonoid R] (n : ℕ) (f : ℕ → ℕ → R) :
    (∑ v ∈ Icc 1 n, ∑ a ∈ slice n v, f a v) =
      ∑ m ∈ Ioo (edge n) (n-edge n), ∑ a ∈ left n m, f a (m/a) := by
  rw [sum_sigma',sum_sigma']
  refine sum_bij (fun z _ => ⟨z.2*z.1,z.2⟩) ?_ ?_ ?_ ?_
  · rintro ⟨v,a⟩ h
    obtain ⟨ha,hv,hw⟩ := mem_filter.mp (mem_sigma.mp h).2
    have ha0 : 0 < a := aa_pos ha
    have hv0 : 0 < v := (mem_Icc.mp (mem_sigma.mp h).1).1
    refine mem_sigma.mpr ⟨hw,mem_filter.mpr ⟨Nat.mem_divisors.mpr
      ⟨dvd_mul_right a v,(Nat.mul_pos ha0 hv0).ne'⟩,(mem_Ioc.mp ha).1,(mem_Ioc.mp ha).2,?_⟩⟩
    change U n < a*v/a
    rwa [Nat.mul_div_cancel_left _ ha0]
  · rintro ⟨v,a⟩ h ⟨w,b⟩ k he
    have hab : a=b := congrArg (fun z : (m : ℕ) × ℕ => z.2) he
    have hvw : a*v=b*w := congrArg Sigma.fst he
    subst b
    have ha : 0 < a := aa_pos (mem_filter.mp (mem_sigma.mp h).2).1
    rw [Nat.eq_of_mul_eq_mul_left ha hvw]
  · rintro ⟨m,a⟩ h
    obtain ⟨hm,ha⟩ := mem_sigma.mp h
    obtain ⟨hd,h1,h2,hv⟩ := mem_filter.mp ha
    have hmN := (mem_Ioo.mp hm).2.le.trans (Nat.sub_le ..)
    have he : a*(m/a)=m := Nat.mul_div_cancel' (Nat.dvd_of_mem_divisors hd)
    refine ⟨⟨m/a,a⟩,mem_sigma.mpr ⟨mem_Icc.mpr ⟨(Nat.zero_le _).trans_lt hv,
      (Nat.div_le_self ..).trans hmN⟩,mem_filter.mpr ⟨mem_Ioc.mpr ⟨h1,h2⟩,hv,?_⟩⟩,?_⟩
    · exact he.symm ▸ hm
    · change (⟨a*(m/a),a⟩ : (m : ℕ) × ℕ) = ⟨m,a⟩
      rw [he]
  · rintro ⟨v,a⟩ h
    have ha : 0 < a := aa_pos (mem_filter.mp (mem_sigma.mp h).2).1
    exact congrArg (f a) (Nat.mul_div_cancel_left v ha).symm

theorem swap_mass (n : ℕ) (f : ℕ → ℕ → ℕ → ℝ) :
    mass n f = ∑ a ∈ aa n, ∑ b ∈ aa n, ∑ v ∈ band n a b, (v:ℝ)*f v a b := by
  unfold mass
  have he (v : ℕ) : (v:ℝ) * (∑ b ∈ slice n v, ∑ a ∈ slice n v, f v a b) =
      ∑ a ∈ aa n, ∑ b ∈ aa n, if win n a v ∧ win n b v then (v:ℝ)*f v a b else 0 := by
    rw [sum_comm]
    simp only [slice,Finset.sum_filter,mul_sum,mul_ite,mul_zero]
    refine sum_congr rfl fun a _ => ?_
    by_cases ha : win n a v <;> simp [ha]
  simp_rw [he]
  rw [sum_comm]
  refine sum_congr rfl fun a _ => ?_
  rw [sum_comm]
  exact sum_congr rfl fun _ _ => (Finset.sum_filter ..).symm

theorem slice_card {n v : ℕ} (hv : 1 ≤ v) :
    (v:ℝ) * (slice n v).card ≤ n := by
  have sub : slice n v ⊆ Icc 1 (n/v) := fun _ h =>
    mem_Icc.mpr ⟨aa_pos (mem_filter.mp h).1,(Nat.le_div_iff_mul_le hv).mpr (win_le (mem_filter.mp h).2)⟩
  have hs : (slice n v).card ≤ n/v := (card_le_card sub).trans (by simp)
  exact_mod_cast (Nat.mul_le_mul_left v hs).trans (Nat.mul_div_le n v)

theorem sum_weight {n : ℕ} (hn : 1 ≤ n) :
    (∑ v ∈ Icc 1 n, ∑ a ∈ slice n v, weight n v a ^ 2) ≤ 2 * n * L n ^ 32 := by
  rw [product_sum n (fun a v => weight n v a ^ 2)]
  let I := Ioo (edge n) (n-edge n)
  have hm (m : ℕ) (h : m ∈ I) : 0 < m ∧ m < n :=
    ⟨(Nat.zero_le _).trans_lt (mem_Ioo.mp h).1,(mem_Ioo.mp h).2.trans_le (Nat.sub_le ..)⟩
  have bound (m : ℕ) (h : m ∈ I) :
      (∑ a ∈ left n m, weight n (m/a) a ^ 2) ≤ tau m ^ 5 + tau (n-m) ^ 5 := by
    have hp := tau_nonneg m
    have hq := tau_nonneg (n-m)
    calc
      _ ≤ ∑ _ ∈ left n m, (tau m * tau (n-m))^2 := by
        refine sum_le_sum fun a ha => ?_
        have hd := Nat.dvd_of_mem_divisors (mem_filter.mp ha).1
        rw [weight,Nat.mul_div_cancel' hd]
        exact pow_le_pow_left₀ (mul_nonneg (tau_nonneg _) hq)
          (mul_le_mul_of_nonneg_right (tau_dvd hd (hm m h).1) hq) _
      _ ≤ tau m * (tau m * tau (n-m))^2 := by
        rw [sum_const,nsmul_eq_mul]
        exact mul_le_mul_of_nonneg_right
          (Nat.cast_le.mpr (card_le_card (filter_subset _ _))) (sq_nonneg _)
      _ ≤ _ := by
        rcases le_total (tau m) (tau (n-m)) with h|h
        · apply le_add_of_nonneg_of_le (by positivity)
          calc
            _ ≤ tau (n-m) * (tau (n-m) * tau (n-m))^2 := by gcongr
            _ = _ := by ring
        · apply le_add_of_le_of_nonneg _ (by positivity)
          calc
            _ ≤ tau m * (tau m * tau m)^2 := by gcongr
            _ = _ := by ring
  have h1 : (∑ m ∈ I, tau m ^ 5) ≤ n * L n ^ 32 := by
    refine le_trans (sum_le_sum_of_subset_of_nonneg ?_ (fun i _ _ => pow_nonneg (tau_nonneg i) 5)) (tau_fifth hn)
    exact fun m h => mem_Icc.mpr ⟨(hm m h).1,(hm m h).2.le⟩
  have h2 : (∑ m ∈ I, tau (n-m) ^ 5) ≤ n * L n ^ 32 := by
    apply le_trans _ (tau_fifth hn)
    refine sum_le_sum_of_injOn (fun m => n-m) ?_ ?_ (fun _ _ => le_rfl) (fun i _ _ => pow_nonneg (tau_nonneg i) 5)
    · intro x hx y hy he
      have := hm x hx
      have := hm y hy
      dsimp only at he
      omega
    · intro z hz
      obtain ⟨m,h,rfl⟩ := mem_image.mp hz
      exact mem_Icc.mpr ⟨Nat.sub_pos_of_lt (hm m h).2,Nat.sub_le ..⟩
  apply (sum_le_sum bound).trans
  rw [sum_add_distrib]
  linarith only [h1,h2]

theorem regular_mass {n : ℕ} (hn : 1 ≤ n) :
    mass n (fun v a b => weight n v a * weight n v b) ≤ 2 * (n:ℝ)^2 * L n ^ 32 := by
  calc
    _ ≤ ∑ v ∈ Icc 1 n, (n:ℝ) * ∑ a ∈ slice n v, weight n v a ^ 2 := by
      refine sum_le_sum fun v hv => ?_
      rw [sum_comm, ← sum_mul_sum, ← sq]
      have hd := sum_mul_sq_le_sq_mul_sq (slice n v) (fun _ => (1:ℝ)) (weight n v)
      simp only [one_mul,one_pow,sum_const,nsmul_eq_mul,mul_one] at hd
      apply (mul_le_mul_of_nonneg_left hd (Nat.cast_nonneg _)).trans
      rw [← mul_assoc]
      exact mul_le_mul_of_nonneg_right (slice_card (mem_Icc.mp hv).1)
        (sum_nonneg (fun _ _ => sq_nonneg _))
    _ ≤ _ := by
      rw [← mul_sum]
      exact (mul_le_mul_of_nonneg_left (sum_weight hn) (Nat.cast_nonneg _)).trans (by ring_nf; exact le_rfl)

#print axioms regular_mass

end GoldbachCollab.MajorBridge
end
