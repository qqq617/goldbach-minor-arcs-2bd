import LowEnergy
import LowInterval

/-! The free summation variable can be arbitrarily long. For a small product
we evaluate its finite Fourier sum before taking absolute values. -/

noncomputable section
open Finset B13BoundedStepProductSavingProof
open Conjectures.Goldbach.AnalyticLargeSieve_aux
open B13BilateralVaughanReductionProof.DyadicMixedB4EnergyTail
open scoped Classical
namespace GoldbachB13Mid.Low

set_option maxHeartbeats 700000 in
theorem full_prefix {q : ℕ} [NeZero q] (hq : 1 < q) (h : ZMod q) (hh : h ≠ 0) (J : ℕ) :
    (∑ j ∈ Icc 1 J, ZMod.stdAddChar (h*(j : ZMod q))) =
      (q : ℂ) * intIntervalFourierCoefficient q 0 J h := by
  let e := (ZMod.stdAddChar : AddChar (ZMod q) ℂ)
  have hq' : (q : ℂ) ≠ 0 := by exact_mod_cast NeZero.ne q
  have ne : (1 : ℂ) - e h ≠ 0 := by
    intro hz
    have : e h = e 0 := by rw [AddChar.map_zero_eq_one]; exact (sub_eq_zero.mp hz).symm
    exact hh (ZMod.injective_stdAddChar this)
  rw [intIntervalFourierCoefficient, dft_residue_ramp_of_ne_zero q hq h hh]
  simp only [Int.cast_zero, mul_zero, AddChar.map_zero_eq_one, Int.cast_natCast]
  change (∑ j ∈ Icc 1 J, e (h*(j : ZMod q))) =
    (q : ℂ) * ((1 - e (h*(J : ZMod q))) * ((q : ℂ)⁻¹ * (e h / (1-e h))))
  induction J with
  | zero => simp
  | succ J ih =>
    have hi : Icc 1 (J+1) = insert (J+1) (Icc 1 J) := by
      ext j
      simp only [mem_Icc, mem_insert]
      omega
    rw [hi, sum_insert (by simp), ih, Nat.cast_add, Nat.cast_one, mul_add, mul_one,
      AddChar.map_add_eq_mul]
    field_simp
    ring

theorem free_l1 {q n : ℕ} (hq : 1 < q) (hqn : q ≤ n) (J : ℕ) :
    (∑ a ∈ numerators q, ‖∑ j ∈ Icc 1 J, reducedFractionExponential ⟨q,a⟩ j‖) ≤
      (q : ℝ) * logBudget n := by
  let : NeZero q := ⟨by omega⟩
  let H := (univ : Finset (ZMod q)).filter fun h => h ≠ 0
  let c (a : ℕ) := (a : ZMod q)
  have hN (a : ℕ) (ha : a ∈ numerators q) : c a ≠ 0 := by
    obtain ⟨ha',haco⟩ := mem_filter.mp ha
    have hal := mem_range.mp ha'
    intro h
    have h0 : a = 0 := ((ZMod.natCast_eq_natCast_iff a 0 q).mp (by simpa [c] using h)).eq_of_lt_of_lt
      hal (by omega)
    subst a
    have : q = 1 := by simpa using haco
    omega
  have hi : Set.InjOn c (numerators q : Set ℕ) := by
    intro a ha b hb h
    exact ((ZMod.natCast_eq_natCast_iff a b q).mp h).eq_of_lt_of_lt
      (mem_range.mp (mem_filter.mp ha).1) (mem_range.mp (mem_filter.mp hb).1)
  have hsub : (numerators q).image c ⊆ H := by
    intro h hh
    obtain ⟨a, ha, rfl⟩ := mem_image.mp hh
    exact mem_filter.mpr ⟨mem_univ _, hN a ha⟩
  have he (a : ℕ) (ha : a ∈ numerators q) :
      ‖∑ j ∈ Icc 1 J, reducedFractionExponential ⟨q,a⟩ j‖ =
        (q : ℝ) * ‖intIntervalFourierCoefficient q 0 J (c a)‖ := by
    have hpos (j : ℕ) :
        reducedFractionExponential ⟨q,a⟩ j = ZMod.stdAddChar (c a*(j : ZMod q)) := by
      have h (z : ℤ) : Ex ((z : ℝ) / q) = ZMod.stdAddChar (z : ZMod q) := by
        rw [ZMod.stdAddChar_coe, Ex]
        congr 1
        push_cast
        ring
      change Ex ((j : ℝ)*((a : ℝ)/q)) = _
      rw [show (j : ℝ)*((a : ℝ)/q) = (((a:ℤ) * (j:ℤ) : ℤ) : ℝ) / q by push_cast; ring, h]
      push_cast
      rfl
    simp_rw [hpos]
    rw [full_prefix hq (c a) (hN a ha), norm_mul, Complex.norm_natCast]
  rw [sum_congr rfl he, ← mul_sum]
  have hlog : 1 + Real.log (q : ℝ) ≤ logBudget n := by
    have hk : (q : ℝ) ≤ n := by exact_mod_cast hqn
    exact add_le_add le_rfl (Real.log_le_log (by positivity) (by linarith))
  apply mul_le_mul_of_nonneg_left _ (Nat.cast_nonneg q)
  have hSum := sum_norm_int_interval_fourier_coefficient_le q 0 J
  refine le_trans ?_ (hSum.trans hlog)
  have hIm := sum_le_sum_of_subset_of_nonneg
    (f := fun h : ZMod q => ‖intIntervalFourierCoefficient q 0 J h‖)
    hsub (fun _ _ _ => norm_nonneg _)
  rw [sum_image hi] at hIm
  exact hIm

def oneColumn (n w : ℕ) (s : Finset Item) (β : Item → ℂ) (t : Mode) : ℂ :=
  ∑ i ∈ s, β i * piece n w i t

theorem oneColumn_bound {n w q : ℕ} (hn : 1 ≤ n) (hw : 1 ≤ w) (hq : 1 ≤ q)
    {s : Finset Item} (hs : s ⊆ largeStepItems n)
    {T : ℝ} (hT : (w.divisors.card : ℝ) ≤ T) (β : Item → ℂ)
    (hβ : ∀ i ∈ s, ‖β i‖ ≤ logBudget n) (a : ℕ) :
    ‖oneColumn n w s β ⟨q,a⟩‖ ≤ logBudget n * T * logBudget n * (q : ℝ)⁻¹ := by
  let S := column n q w s
  have he : oneColumn n w s β ⟨q,a⟩ =
      ∑ i ∈ S, β i * (modulus w i : ℂ)⁻¹ *
        Ex (-(rep n w i : ℝ) * ((a : ℝ)/q)) := by
    unfold S column
    rw [sum_filter]
    refine sum_congr rfl fun i _ => ?_
    by_cases h : active n w q i <;> simp [piece, h, mul_assoc]
  rw [he]
  refine (norm_sum_le ..).trans ?_
  simp only [norm_mul, norm_Ex, mul_one]
  have h := column_norm hn hw hq hs (fun _ hi => step_le_n hn (hs hi))
    (harmonic_n hn) hT (zero_le_one.trans (one_le_logBudget n)) (fun _ => β) hβ
  simpa only [norm_mul] using h

theorem free_q {n w q : ℕ} (hn : 1 ≤ n) (hw : 1 ≤ w) (hq : 1 ≤ q) (hqn : q ≤ n)
    {s : Finset Item} (hs : s ⊆ largeStepItems n)
    {T : ℝ} (hT : (w.divisors.card : ℝ) ≤ T) (β : Item → ℂ)
    (hβ : ∀ i ∈ s, ‖β i‖ ≤ logBudget n) (J : ℕ) :
    ‖∑ a ∈ numerators q, oneColumn n w s β ⟨q,a⟩ *
        ∑ j ∈ Icc 1 J, reducedFractionExponential ⟨q,a⟩ j‖ ≤ T * logBudget n ^ 3 := by
  have hL := zero_le_one.trans (one_le_logBudget n)
  have hT0 := (Nat.cast_nonneg _).trans hT
  rcases hq.eq_or_lt with rfl|hq'
  · have he (a : ℕ) : oneColumn n w s β ⟨1,a⟩ = 0 := by
      refine sum_eq_zero fun i hi => ?_
      have hno : ¬active n w 1 i := fun h =>
        (largeStepItem_data (hs hi)).1.2.2.1.one_lt.not_ge (Nat.le_of_dvd (by decide) h.2.2.2)
      simp [piece, hno]
    simp only [he, zero_mul, sum_const_zero, norm_zero]
    positivity
  let C := logBudget n * T * logBudget n * (q : ℝ)⁻¹
  have hC : 0 ≤ C := by unfold C; positivity
  calc
    _ ≤ ∑ a ∈ numerators q, C * ‖∑ j ∈ Icc 1 J, reducedFractionExponential ⟨q,a⟩ j‖ := by
      refine (norm_sum_le ..).trans (sum_le_sum fun a _ => ?_)
      rw [norm_mul]
      exact mul_le_mul_of_nonneg_right (oneColumn_bound hn hw hq hs hT β hβ a) (norm_nonneg _)
    _ ≤ C * ((q : ℝ) * logBudget n) := by
      rw [← mul_sum]
      exact mul_le_mul_of_nonneg_left (free_l1 hq' hqn J) hC
    _ = _ := by
      have hq0 : (0 : ℝ) < q := by exact_mod_cast hq
      unfold C
      field_simp

theorem free_bound {n w D : ℕ} (hn : 1 ≤ n) (hw : 1 ≤ w) (hD : D ≤ n)
    {s : Finset Item} (hs : s ⊆ largeStepItems n)
    {T : ℝ} (hT : (w.divisors.card : ℝ) ≤ T) (β : Item → ℂ)
    (hβ : ∀ i ∈ s, ‖β i‖ ≤ logBudget n) (J : ℕ) :
    ‖∑ j ∈ Icc 1 J, ∑ i ∈ s, β i * wave n D w i j‖ ≤
      D * T * logBudget n ^ 3 := by
  have he : (∑ j ∈ Icc 1 J, ∑ i ∈ s, β i * wave n D w i j) =
      ∑ t ∈ reducedFractionModes D, oneColumn n w s β t *
        ∑ j ∈ Icc 1 J, reducedFractionExponential t j := by
    conv_rhs => simp only [mul_sum]
    conv_rhs => rw [sum_comm]
    refine sum_congr rfl fun j _ => ?_
    simp only [wave, oneColumn, mul_sum, sum_mul, mul_assoc]
    rw [sum_comm]
  rw [he, reducedFractionModes, sum_sigma]
  refine (norm_sum_le ..).trans ((sum_le_sum fun q hq =>
    free_q hn hw (mem_Icc.mp hq).1 ((mem_Icc.mp hq).2.trans hD) hs hT β hβ J).trans_eq ?_)
  rw [sum_const, nsmul_eq_mul, Nat.card_Icc, Nat.add_sub_cancel]
  ring

end GoldbachB13Mid.Low
end

#print axioms GoldbachB13Mid.Low.free_l1
#print axioms GoldbachB13Mid.Low.free_bound
