import LowTailReindex
import LowTailSieve

/-! Short columns x=aj. Complete each interval in c before applying the sieve. -/

noncomputable section
open Finset
open B13BilateralVaughanReductionProof.DyadicMixedB4EnergyTail
open scoped Classical
namespace GoldbachB13Mid.Low

def tailModelAt {n : ℕ} (u : Zone n) (D h c x : ℕ) : ℂ :=
  ∑ i ∈ u.items, labelSum u h x i c * wave n D x i c

abbrev tailModel {n : ℕ} (u : Zone n) := tailModelAt u u.V

def tailPredictAt {n : ℕ} (u : Zone n) (D h : ℕ) : ℂ :=
  ∑ c ∈ cGroup n h, cWeight n c * ∑ x ∈ Icc 1 ((n-1)/c), tailModelAt u D h c x

abbrev tailPredict {n : ℕ} (u : Zone n) := tailPredictAt u u.V

def labelTwist {n : ℕ} (u : Zone n) (h : ℕ) (k : Freq n) (x : ℕ) (i : Item) : ℂ :=
  ∑ a ∈ tailLabels n h x i,
    itemCoefficient i * leftDivisorWeight n a * intervalHat (cLo u i a) (cHi n a x) k

theorem label_bound {n h x : ℕ} (hn : 1 ≤ n) (hx : 0 < x) (hxN : x ≤ n)
    {i : Item} (hi : i ∈ largeStepItems n)
    {T : ℝ} (hT : 0 ≤ T) (hDiv : ∀ m ≤ n, (m.divisors.card : ℝ) ≤ T)
    (f : ℕ → ℂ) {M : ℝ} (hM : 0 ≤ M) (hf : ∀ a, ‖f a‖ ≤ M) :
    ‖∑ a ∈ tailLabels n h x i, itemCoefficient i * leftDivisorWeight n a * f a‖ ≤
      T^2 * logBudget n * M := by
  have hL := zero_le_one.trans (one_le_logBudget n)
  have hCard : ((tailLabels n h x i).card : ℝ) ≤ T :=
    (show ((tailLabels n h x i).card : ℝ) ≤ (x.divisors.card : ℝ) by
      exact_mod_cast tail_labels_card i).trans (hDiv x hxN)
  calc
    _ ≤ ∑ _a ∈ tailLabels n h x i, logBudget n * T * M := by
      refine (norm_sum_le ..).trans (sum_le_sum fun a ha => ?_)
      have haN := (Nat.le_of_dvd hx (Nat.dvd_of_mem_divisors (mem_filter.mp ha).1)).trans hxN
      rw [norm_mul, norm_mul]
      exact mul_le_mul (mul_le_mul (item_norm hn hi)
        ((left_norm n a).trans (hDiv a haN)) (norm_nonneg _) hL)
        (hf a) (norm_nonneg _) (by positivity)
    _ = ((tailLabels n h x i).card : ℝ) * (logBudget n * T * M) := by rw [sum_const, nsmul_eq_mul]
    _ ≤ T * (logBudget n * T * M) := mul_le_mul_of_nonneg_right hCard (by positivity)
    _ = _ := by ring

theorem label_plain {n h x : ℕ} (u : Zone n) (hn : 1 ≤ n) (hx : 0 < x) (hxN : x ≤ n)
    {i : Item} (hi : i ∈ largeStepItems n)
    {T : ℝ} (hT : 0 ≤ T) (hDiv : ∀ m ≤ n, (m.divisors.card : ℝ) ≤ T) (c : ℕ) :
    ‖labelSum u h x i c‖ ≤ T^2 * logBudget n := by
  let f (a : ℕ) := if cLo u i a < c ∧ c ≤ cHi n a x then (1 : ℂ) else 0
  have hf (a : ℕ) : ‖f a‖ ≤ 1 := by unfold f; split <;> simp
  simpa only [labelSum, f, mul_ite, mul_one, mul_zero] using
    label_bound (h := h) hn hx hxN hi hT hDiv f zero_le_one hf

theorem cHi_le (n a x : ℕ) : cHi n a x ≤ n :=
  (min_le_right ..).trans ((Nat.div_le_self ..).trans (Nat.sub_le ..))

theorem label_twisted {n h x : ℕ} (u : Zone n) (hn : 1 ≤ n) (hx : 0 < x) (hxN : x ≤ n)
    {i : Item} (hi : i ∈ largeStepItems n)
    {T : ℝ} (hT : 0 ≤ T) (hDiv : ∀ m ≤ n, (m.divisors.card : ℝ) ≤ T) (k : Freq n) :
    ‖labelTwist u h k x i‖ ≤ T^2 * logBudget n * major k :=
  label_bound hn hx hxN hi hT hDiv _ (major_nonneg k) (fun a => norm_intervalHat (cHi_le n a x) k)

theorem label_expand {n h c : ℕ} (u : Zone n) (hc : c ∈ Icc 1 n) (x : ℕ) (i : Item) :
    labelSum u h x i c = ∑ k : Freq n, phase k c * labelTwist u h k x i := by
  unfold labelSum labelTwist
  simp only [mul_sum]
  conv_rhs => rw [sum_comm]
  refine sum_congr rfl fun a _ => ?_
  have hE := interval_expand (a := cLo u i a) (cHi_le n a x) hc
  let P := cLo u i a < c ∧ c ≤ cHi n a x
  have he : (if P then itemCoefficient i * leftDivisorWeight n a else 0) =
      itemCoefficient i * leftDivisorWeight n a * (if P then (1 : ℂ) else 0) := by
    by_cases hh : P <;> simp [hh]
  unfold P at he
  rw [he, hE, mul_sum]
  exact sum_congr rfl fun _ _ => by ring

theorem tail_correction {n D : ℕ} (u : Zone n) (hCap : ∀ i ∈ u.items, itemStep i ≤ D) (hn : 1 ≤ n) (h : ℕ)
    {T : ℝ} (hT : 0 ≤ T) (hDiv : ∀ m ≤ n, (m.divisors.card : ℝ) ≤ T) :
    ‖tailFull u h - tailPredictAt u D h‖ ≤ (n : ℝ)^(145/256 : ℝ) * T^5 * (logBudget n)^3 := by
  have hL := zero_le_one.trans (one_le_logBudget n)
  have hW : cGroup n h ⊆ Icc 1 n := fun c hc => (c_range hn (mem_filter.mp hc).1).1
  have hα (c : ℕ) (hc : c ∈ cGroup n h) : ‖cWeight n c‖ ≤ T * logBudget n :=
    norm_cWeight (mem_Icc.mp (hW hc)).2 (hDiv _ (mem_Icc.mp (hW hc)).2)
  refine (sum_point_error (T := T) hn hW (cWeight n)
    (by positivity : 0 ≤ T * logBudget n) (by positivity : 0 ≤ T^2 * logBudget n) hα
    (tailPoint u h) (tailModelAt u D h) ?_).trans_eq (by ring)
  intro c hc x hx hN
  have hc0 := (mem_Icc.mp (hW hc)).1
  have hxN : x ≤ n := (Nat.le_mul_of_pos_left x hc0).trans hN.le
  exact weighted_point_error (Nat.mul_pos hc0 hx) hN (u.sub)
    hCap hT hDiv (fun i => labelSum u h x i c) (by positivity)
    (fun _ hi => label_plain u hn hx hxN (u.sub hi) hT hDiv c)

theorem tail_extend {n h c J : ℕ} (u : Zone n) (hc : 0 < c) (hJ : (n-1)/c ≤ J) :
    (∑ x ∈ Icc 1 ((n-1)/c), tailModel u h c x) = ∑ x ∈ Icc 1 J, tailModel u h c x := by
  refine sum_subset (Icc_subset_Icc_right hJ) ?_
  intro x hx hNo
  have hx0 := (mem_Icc.mp hx).1
  have hBad : ¬ c ≤ (n-1)/x := by
    intro hcx
    have hxc : x*c ≤ n-1 := by rw [Nat.mul_comm]; exact (Nat.le_div_iff_mul_le hx0).mp hcx
    exact hNo (mem_Icc.mpr ⟨hx0, (Nat.le_div_iff_mul_le hc).mpr hxc⟩)
  refine sum_eq_zero fun i _ => mul_eq_zero_of_left ?_ _
  exact sum_eq_zero fun a _ => ite_eq_right (fun h => hBad (h.2.trans (min_le_right ..)))

def longPiece {n : ℕ} (u : Zone n) (h J R : ℕ) (W : Finset ℕ) (k : Freq n) : ℂ :=
  ∑ c ∈ Ico 1 (1+R), (supported W (cWeight n) c * phase k c) *
    ∑ x ∈ Icc 1 J, ∑ i ∈ u.items,
      labelTwist u h k x i * wave n (u.V) x i c

theorem tail_expand {n h J R : ℕ} (u : Zone n) (hRn : R ≤ n) {W : Finset ℕ} (hW : W ⊆ Icc 1 R) :
    (∑ c ∈ W, cWeight n c * ∑ x ∈ Icc 1 J, tailModel u h c x) =
      ∑ k : Freq n, longPiece u h J R W k := by
  have hI : W ⊆ Ico 1 (1+R) := by
    intro c hc
    obtain ⟨hc1, hcR⟩ := mem_Icc.mp (hW hc)
    exact mem_Ico.mpr ⟨hc1, by omega⟩
  unfold longPiece
  conv_rhs => rw [sum_comm]
  refine Eq.trans ?_ (sum_subset hI (fun c _ hc => by simp [supported, hc]))
  refine sum_congr rfl fun c hc => ?_
  have hc' : c ∈ Icc 1 n := (hW.trans (Icc_subset_Icc_right hRn)) hc
  simp only [tailModel, tailModelAt, supported, ite_eq_left hc, mul_sum]
  conv_rhs => rw [sum_comm]
  refine sum_congr rfl fun x _ => ?_
  conv_rhs => rw [sum_comm]
  refine sum_congr rfl fun i _ => ?_
  rw [label_expand u hc', sum_mul, mul_sum]
  exact sum_congr rfl fun _ _ => by ring

theorem tail_block {n h J R : ℕ} (u : Zone n) (hn : 1 ≤ n) (hRn : R ≤ n)
    (hR : (R : ℝ) ≤ (u.V : ℝ)^2)
    (hJ : J ≤ floorPow n (111/256 : ℝ))
    {T : ℝ} (hT : 1 ≤ T) (hDiv : ∀ m ≤ n, (m.divisors.card : ℝ) ≤ T)
    {W : Finset ℕ} (hW : W ⊆ Icc 1 R) (hMass : J*W.card ≤ n) :
    ‖∑ c ∈ W, cWeight n c * ∑ x ∈ Icc 1 J, tailModel u h c x‖ ≤
      8 * Real.sqrt n * (u.V : ℝ) * T^5 * (logBudget n)^5 := by
  let s := u.items
  let B := floorPow n (111/256 : ℝ)
  let V := u.V
  let L := logBudget n
  let C := 4 * Real.sqrt n * V * T^5 * L^4
  have hnR : (1 : ℝ) ≤ n := by exact_mod_cast hn
  have hVn : V ≤ n := u.maxV.trans (Nat.floor_le_of_le (Real.rpow_le_self_of_one_le hnR (by norm_num)))
  have hJn : J ≤ n := hJ.trans (Nat.floor_le_of_le (Real.rpow_le_self_of_one_le hnR (by norm_num)))
  have hL : 1 ≤ L := one_le_logBudget n
  have hL0 := zero_le_one.trans hL
  have hT0 := zero_le_one.trans hT
  have hC : 0 ≤ C := by unfold C; positivity
  have hs : s ⊆ largeStepItems n := u.sub
  have hb (i : Item) (hi : i ∈ s) : B ≤ i.1 := (largeStepItem_data (hs hi)).1.1.le
  have hJDiv (x : ℕ) (hx : x ∈ Icc 1 J) := hDiv x ((mem_Icc.mp hx).2.trans hJn)
  have hα (c : ℕ) (hc : c ∈ W) : ‖cWeight n c‖ ≤ T * L :=
    norm_cWeight ((mem_Icc.mp (hW hc)).2.trans hRn) (hDiv _ ((mem_Icc.mp (hW hc)).2.trans hRn))
  have hEach (k : Freq n) : ‖longPiece u h J R W k‖ ≤ C * major k := by
    let M := major k
    have hM : 0 ≤ M := major_nonneg k
    have hβ (x : ℕ) (hx : x ∈ Icc 1 J) (i : Item) (hi : i ∈ s) :
        ‖labelTwist u h k x i‖ ≤ T^2 * L * M :=
      label_twisted u hn (mem_Icc.mp hx).1 ((mem_Icc.mp hx).2.trans hJn) (hs hi) hT0 hDiv k
    have hS := short_column_sieve hn hJ hR hs hVn hb hL (harmonic_n hn) hT (hDiv n le_rfl) hJDiv
      (by positivity : 0 ≤ T^2 * L * M) (labelTwist u h k) hβ
      (fun c => supported W (cWeight n) c * phase k c)
    have hZ := z_square hW k (cWeight n) hα
    have hMassR : (J : ℝ) * W.card ≤ n := by exact_mod_cast hMass
    apply le_of_sq_le_sq _ (mul_nonneg hC hM)
    refine hS.trans ?_
    calc
      _ ≤ 10 * J * (V : ℝ)^2 * (T^2*L*M)^2 * T^3 * L^3 * (W.card * (T*L)^2) :=
        mul_le_mul_of_nonneg_left hZ (by positivity)
      _ = 10 * ((J : ℝ) * W.card) * (V : ℝ)^2 * T^9 * L^7 * M^2 := by ring
      _ ≤ 16 * (n : ℝ) * (V : ℝ)^2 * T^10 * L^8 * M^2 := by gcongr <;> norm_num
      _ = (C*M)^2 := by
        unfold C
        simp only [mul_pow, Real.sq_sqrt (Nat.cast_nonneg n)]
        ring
  rw [tail_expand u hRn hW]
  refine (norm_sum_le ..).trans ((sum_le_sum fun k _ => hEach k).trans ?_)
  rw [← mul_sum]
  exact (mul_le_mul_of_nonneg_left (major_sum n) hC).trans_eq (by unfold C L V; ring)

end GoldbachB13Mid.Low
end
#print axioms GoldbachB13Mid.Low.tail_correction
#print axioms GoldbachB13Mid.Low.tail_block
