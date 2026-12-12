import LowTailBlock

/-! End of the low-modulus elimination. -/

noncomputable section
open Finset Filter
open B13BilateralVaughanReductionProof DyadicMixedB4EnergyTail
open scoped Classical

namespace GoldbachB13Mid
namespace Low

theorem predict_bound {n : ℕ} (hn : 2 ≤ n) (hScale : (2 : ℝ) ≤ (n : ℝ)^(1/1024 : ℝ)) (u : Zone n)
    (h : ℕ) {T : ℝ} (hT : 1 ≤ T) (hDiv : ∀ m ≤ n, (m.divisors.card : ℝ) ≤ T) :
    ‖tailPredict u h‖ ≤ 40 * Real.sqrt n * (u.V : ℝ) *
      T^5 * (logBudget n)^6 := by
  let R := floorPow n (15/16 : ℝ)
  let V := u.V
  let B := floorPow n (111/256 : ℝ)
  let W := cGroup n h
  let F (c : ℕ) := cWeight n c * ∑ x ∈ Icc 1 ((n-1)/c), tailModel u h c x
  let I := Icc 0 (Nat.log 2 R)
  let Wk (k : ℕ) := W.filter (fun c => Nat.log 2 c = k)
  let C := 8 * Real.sqrt n * V * T^5 * (logBudget n)^5
  have hn1 : 1 ≤ n := by omega
  have hnR : (1 : ℝ) ≤ n := by exact_mod_cast hn1
  have hRn : R ≤ n := Nat.floor_le_of_le (Real.rpow_le_self_of_one_le hnR (by norm_num))
  have hW : W ⊆ Icc 1 R := by
    intro c hc
    have hC := mem_Ioc.mp (mem_filter.mp (mem_filter.mp hc).1).1
    exact mem_Icc.mpr ⟨(Nat.zero_le _).trans_lt hC.1, hC.2⟩
  have hL := zero_le_one.trans (one_le_logBudget n)
  have hT0 := zero_le_one.trans hT
  have hC : 0 ≤ C := by unfold C; positivity
  have hMap (c : ℕ) (hc : c ∈ W) : Nat.log 2 c ∈ I :=
    mem_Icc.mpr ⟨Nat.zero_le _, Nat.log_mono_right (mem_Icc.mp (hW hc)).2⟩
  have hLocal (k : ℕ) : ‖∑ c ∈ Wk k, F c‖ ≤ C := by
    let D := 2^k
    let J := min B ((n-1)/D)
    have hkW : Wk k ⊆ W := filter_subset ..
    have hLo (c : ℕ) (hc : c ∈ Wk k) : D ≤ c := by
      have hc0 : 0 < c := (mem_Icc.mp (hW (hkW hc))).1
      have h := Nat.pow_log_le_self 2 hc0.ne'
      rwa [(mem_filter.mp hc).2] at h
    have hSub : Wk k ⊆ Ico D (D*2) := by
      intro c hc
      have h := Nat.lt_pow_succ_log_self (b := 2) (by decide : 1 < 2) c
      rw [(mem_filter.mp hc).2, pow_succ] at h
      exact mem_Ico.mpr ⟨hLo c hc, h⟩
    have hCard : (Wk k).card ≤ D := by
      refine (card_le_card hSub).trans ?_
      rw [Nat.card_Ico]
      omega
    have hMass : J * (Wk k).card ≤ n := (Nat.mul_le_mul (min_le_right ..) hCard).trans
      ((Nat.div_mul_le_self (n-1) D).trans (Nat.sub_le ..))
    have hEq (c : ℕ) (hc : c ∈ Wk k) :
        F c = cWeight n c * ∑ x ∈ Icc 1 J, tailModel u h c x := by
      have hd : 0 < D := by unfold D; positivity
      have hc' := c_range hn1 (mem_filter.mp (hkW hc)).1
      have hJ : (n-1)/c ≤ J := le_min hc'.2 (Nat.div_le_div_left (hLo c hc) hd)
      exact congrArg (cWeight n c * ·) (tail_extend u (mem_Icc.mp hc'.1).1 hJ)
    rw [sum_congr rfl hEq]
    exact tail_block u hn1 hRn ((c_sieve_range hn1 hScale).trans
      (pow_le_pow_left₀ (Nat.cast_nonneg _) (by exact_mod_cast u.minV) 2)) (min_le_left ..) hT hDiv
      (hkW.trans hW) hMass
  change ‖∑ c ∈ W, F c‖ ≤ _
  rw [← sum_fiberwise_of_maps_to hMap F]
  refine (norm_sum_le ..).trans ((sum_le_sum fun k _ => hLocal k).trans ?_)
  rw [sum_const, nsmul_eq_mul, show I.card = Nat.log 2 R + 1 by simp [I, Nat.card_Icc],
    Nat.cast_add, Nat.cast_one]
  exact (mul_le_mul_of_nonneg_right (DyadicMixedB4TailScale.natLog_succ_le hn hRn)
    hC).trans_eq (by unfold C V; ring)

theorem tail_group_bound {n : ℕ} (hn : 2 ≤ n) (hScale : (2 : ℝ) ≤ (n : ℝ)^(1/1024 : ℝ)) (u : Zone n) (hCap : Bounded u)
    {T : ℝ} (hT : 1 ≤ T) (hDiv : ∀ m ≤ n, (m.divisors.card : ℝ) ≤ T) (g : ℕ) :
    ‖tailFull u g‖ ≤ 41 * (Real.sqrt n * u.V) * T^5 * (logBudget n)^6 := by
  let L := logBudget n
  let X := (Real.sqrt n * u.V)
  have hn1 : 1 ≤ n := by omega
  have hT0 := zero_le_one.trans hT
  have hL : 1 ≤ L := one_le_logBudget n
  have hL0 := zero_le_one.trans hL
  have hm := predict_bound hn hScale u g hT hDiv
  have he := tail_correction u hCap hn1 g hT0 hDiv
  have hY : (n : ℝ)^(145/256 : ℝ) ≤ X := sqrt_scale hn1 hScale u.minV
  have hX : 0 ≤ X := by unfold X; positivity
  refine (norm_le_norm_sub_add _ _).trans ((add_le_add he hm).trans ?_)
  change (n : ℝ)^(145/256 : ℝ) * T^5 * L^3 + 40 * Real.sqrt n * u.V * T^5 * L^6 ≤ 41 * X * T^5 * L^6
  rw [mul_assoc 40 (Real.sqrt n)]
  calc
    _ ≤ X*T^5*L^6 + 40*X*T^5*L^6 := by gcongr; norm_num
    _ = _ := by unfold X; ring

theorem tail_prime_bound {n : ℕ} (hn : 2 ≤ n) (hScale : (2 : ℝ) ≤ (n : ℝ)^(1/1024 : ℝ)) (u : Zone n) (hCap : Bounded u)
    {T : ℝ} (hT : 1 ≤ T) (hDiv : ∀ m ≤ n, (m.divisors.card : ℝ) ≤ T) :
    ‖tailPrime u‖ ≤ 41 * (Real.sqrt n * u.V) * T^6 * (logBudget n)^6 := by
  have hT0 := zero_le_one.trans hT
  rw [tail_reindex (by omega) u]
  refine (norm_sum_le ..).trans ((sum_le_sum fun g _ => tail_group_bound hn hScale u hCap hT hDiv g).trans ?_)
  rw [sum_const, nsmul_eq_mul]
  refine (mul_le_mul_of_nonneg_right (hDiv n le_rfl) (by positivity)).trans_eq ?_
  ring

end Low
end GoldbachB13Mid
end

#print axioms GoldbachB13Mid.Low.tail_prime_bound
