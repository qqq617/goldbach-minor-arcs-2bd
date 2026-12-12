import LowConclusion
import LowFree

/-! High-denominator sums. The same variable need not be completed in each
of the three ranges. The denominator test is applied after reducing the
linear congruence in the relevant variable. -/

noncomputable section
open Finset B13BoundedStepProductSavingProof
open B13BilateralVaughanReductionProof.DyadicMixedB4EnergyTail
open scoped Classical
namespace GoldbachB13Mid.Low

abbrev Kernel := ℕ → Item → ℕ → ℂ

def highWave (n D : ℕ) (x : ℕ) (i : Item) (y : ℕ) : ℂ :=
  ∑ t ∈ (reducedFractionModes n).filter (fun t => D < t.1 ∧ active n x t.1 i),
    piece n x i t * reducedFractionExponential t y

theorem highWave_eq {n D : ℕ} (hD : D ≤ n) (x : ℕ) (i : Item) (y : ℕ) :
    highWave n D x i y = wave n n x i y - wave n D x i y := by
  have hSub : (reducedFractionModes n).filter (fun t => t.1 ≤ D) = reducedFractionModes D := by
    ext t
    simp only [mem_filter, reducedFractionModes, mem_sigma, mem_Icc]
    exact ⟨fun h => ⟨⟨h.1.1.1,h.2⟩,h.1.2⟩, fun h => ⟨⟨⟨h.1.1,h.1.2.trans hD⟩,h.2⟩,h.1.2⟩⟩
  unfold highWave wave
  rw [← hSub, sum_filter, sum_filter, ← sum_sub_distrib]
  refine sum_congr rfl fun t _ => ?_
  by_cases ha : active n x t.1 i
  · by_cases h : t.1 ≤ D
    · simp [ha, h, not_lt.mpr h]
    · simp [ha, h, lt_of_not_ge h]
  · simp [ha, piece]

def early {n : ℕ} (u : Zone n) := (shortProducts n).filter fun w => w ≤ n/u.V
def middle {n : ℕ} (u : Zone n) := (shortProducts n).filter fun w => n/u.V < w

def earlyWeight (n w : ℕ) (i : Item) : ℂ := if gate n i w then itemCoefficient i else 0

def midWeight (n w : ℕ) (i : Item) : ℂ :=
  if highFarStripProductCap n < w * itemStep i then itemCoefficient i else 0

def earlyPhase {n : ℕ} (u : Zone n) (g : ℕ) (F : Kernel) : ℂ :=
  ∑ w ∈ early u, longPrimeShiftRemoteWeight n g w *
    ∑ j ∈ Icc 1 ((n-1)/w), ∑ i ∈ shortGroup u g, earlyWeight n w i * F w i j

def middlePhase {n : ℕ} (u : Zone n) (g : ℕ) (F : Kernel) : ℂ :=
  ∑ w ∈ middle u, longPrimeShiftRemoteWeight n g w *
    ∑ j ∈ Icc 1 ((n-1)/w), ∑ i ∈ shortGroup u g, midWeight n w i * F j i w

def latePhase {n : ℕ} (u : Zone n) (h : ℕ) (F : Kernel) : ℂ :=
  ∑ c ∈ cGroup n h, cWeight n c * ∑ x ∈ Icc 1 ((n-1)/c),
    ∑ i ∈ u.items, labelSum u h x i c * F x i c

def spectralGroup {n : ℕ} (u : Zone n) (D g : ℕ) : ℂ :=
  earlyPhase u g (highWave n D) + middlePhase u g (highWave n u.V) +
    latePhase u g (highWave n u.V)

def spectralSum {n : ℕ} (u : Zone n) (D : ℕ) : ℂ :=
  ∑ g ∈ n.divisors, spectralGroup u D g

theorem short_group_sub {n : ℕ} (u : Zone n) (g : ℕ) : shortGroup u g ⊆ largeStepItems n :=
  (filter_subset ..).trans (short_sub u)

theorem early_full {n : ℕ} (hn : 1 ≤ n) (u : Zone n) (g : ℕ) :
    groupOn u g (early u) = earlyPhase u g (wave n n) := by
  refine sum_congr rfl fun w hw => congrArg (_ * ·) (sum_congr rfl fun j hj => ?_)
  have hw0 := (mem_Icc.mp (mem_filter.mp hw).1).1
  have hwj := (Nat.le_div_iff_mul_le hw0).mp (mem_Icc.mp hj).2
  refine sum_congr rfl fun i hi => ?_
  have hi' := short_group_sub u g hi
  rw [wave_exact hi' hn (step_le_n hn hi') (hwj.trans (Nat.sub_le ..)), Nat.mul_comm j w]
  simp only [earlyWeight, ite_mul, zero_mul]

theorem early_low {n D : ℕ} (hn : 1 ≤ n) (hD : D ≤ n) (u : Zone n) (g : ℕ)
    {T : ℝ} (hT : 1 ≤ T) (hDiv : ∀ m ≤ n, (m.divisors.card : ℝ) ≤ T) :
    ‖earlyPhase u g (wave n D)‖ ≤ ((n/u.V : ℕ) : ℝ) * D * T^4 * logBudget n ^ 4 := by
  let W := early u
  let L := logBudget n
  have hL := zero_le_one.trans (one_le_logBudget n)
  have hT0 := zero_le_one.trans hT
  have hs := short_group_sub u g
  have hsub : W ⊆ Icc 1 (n/u.V) := by
    intro w hw
    exact mem_Icc.mpr ⟨(mem_Icc.mp (mem_filter.mp hw).1).1,(mem_filter.mp hw).2⟩
  have hc : (W.card : ℝ) ≤ (n/u.V : ℕ) := by
    exact_mod_cast (card_le_card hsub).trans_eq (by rw [Nat.card_Icc, Nat.add_sub_cancel])
  have hEach (w : ℕ) (hw : w ∈ W) :
      ‖longPrimeShiftRemoteWeight n g w *
        ∑ j ∈ Icc 1 ((n-1)/w), ∑ i ∈ shortGroup u g, earlyWeight n w i * wave n D w i j‖ ≤
        (T^3 * L) * (D * T * L^3) := by
    obtain ⟨hw0,hw'⟩ := mem_Icc.mp (hsub hw)
    have hwN := hw'.trans (Nat.div_le_self ..)
    have hβ (i : Item) (hi : i ∈ shortGroup u g) : ‖earlyWeight n w i‖ ≤ L := by
      unfold earlyWeight
      split
      · exact item_norm hn (hs hi)
      · simpa only [norm_zero] using hL
    rw [norm_mul]
    exact mul_le_mul (norm_longPrimeShiftRemoteWeight_le hw0 hwN g hT0 hDiv)
      (free_bound hn hw0 hD hs (hDiv _ hwN) _ hβ _) (norm_nonneg _) (by unfold L; positivity)
  refine (norm_sum_le ..).trans ((sum_le_sum hEach).trans ?_)
  rw [sum_const, nsmul_eq_mul]
  exact (mul_le_mul_of_nonneg_right hc (by unfold L; positivity)).trans_eq (by unfold L; ring)

theorem early_error {n D : ℕ} (hn : 1 ≤ n) (hD : D ≤ n) (u : Zone n) (g : ℕ)
    {T : ℝ} (hT : 1 ≤ T) (hDiv : ∀ m ≤ n, (m.divisors.card : ℝ) ≤ T) :
    ‖groupOn u g (early u) - earlyPhase u g (highWave n D)‖ ≤
      ((n/u.V : ℕ) : ℝ) * D * T^4 * logBudget n ^ 4 := by
  have he : earlyPhase u g (highWave n D) =
      earlyPhase u g (wave n n) - earlyPhase u g (wave n D) := by
    simp only [earlyPhase, highWave_eq hD, mul_sub, sum_sub_distrib]
  rw [early_full hn, he, sub_sub_cancel]
  exact early_low hn hD u g hT hDiv

theorem middle_raw {n : ℕ} (u : Zone n) (g D : ℕ) :
    middlePhase u g (wave n D) =
      ∑ w ∈ middle u, longPrimeShiftRemoteWeight n g w *
        ∑ j ∈ Icc 1 ((n-1)/w), modelPoint n D (highFarStripProductCap n) (shortGroup u g) w j := by
  simp only [middlePhase, modelPoint, midWeight, ite_mul, zero_mul]

theorem middle_error {n : ℕ} (hn : 2 ≤ n) (hScale : (2 : ℝ) ≤ (n : ℝ)^(1/1024 : ℝ))
    (u : Zone n) (g : ℕ) {T : ℝ} (hT : 1 ≤ T) (hDiv : ∀ m ≤ n, (m.divisors.card : ℝ) ≤ T) :
    ‖groupOn u g (middle u) - middlePhase u g (highWave n u.V)‖ ≤
      51 * (Real.sqrt n * u.V) * T^5 * (logBudget n)^6 := by
  let R := floorPow n (11/12 : ℝ)
  let B := floorPow n (111/256 : ℝ) + 1
  let V := u.V
  let W := middle u
  let s := shortGroup u g
  let α := longPrimeShiftRemoteWeight n g
  let L := logBudget n
  let X := Real.sqrt n * u.V
  have hn1 : 1 ≤ n := by omega
  have hnR : (1 : ℝ) ≤ n := by exact_mod_cast hn1
  have hT0 := zero_le_one.trans hT
  have hL := one_le_logBudget n
  have hL0 := zero_le_one.trans hL
  have hRn : R ≤ n := Nat.floor_le_of_le (Real.rpow_le_self_of_one_le hnR (by norm_num))
  have hVn : u.V ≤ n := u.maxV.trans (Nat.floor_le_of_le (Real.rpow_le_self_of_one_le hnR (by norm_num)))
  have hv : 0 < V := lt_of_lt_of_le (show 0 < longPrimeShiftRemoteModulusCap n from
    Nat.le_floor (Real.one_le_rpow hnR (by norm_num))) u.minV
  have hW : W ⊆ Icc 1 R := filter_subset ..
  have hW' := hW.trans (Icc_subset_Icc_right hRn)
  have hs := short_group_sub u g
  have hb (i : Item) (hi : i ∈ s) : B ≤ i.1 := (largeStepItem_data (hs hi)).1.1
  have hα (w : ℕ) (hw : w ∈ W) : ‖α w‖ ≤ T^3 * L :=
    norm_longPrimeShiftRemoteWeight_le (mem_Icc.mp (hW' hw)).1 (mem_Icc.mp (hW' hw)).2 g hT0 hDiv
  have hJ (w : ℕ) (hw : w ∈ W) : (n-1)/w ≤ V := by
    have hLo := (Nat.div_lt_iff_lt_mul hv).mp (mem_filter.mp hw).2
    have hw0 := (mem_Icc.mp (hW hw)).1
    rw [Nat.mul_comm] at hLo
    exact ((Nat.div_lt_iff_lt_mul hw0).mpr ((Nat.sub_le ..).trans_lt hLo)).le
  have hm := model_bound (K := highFarStripProductCap n) hn (n_cap n) hRn hVn
    (Nat.succ_pos _) hv ((geometry hn1 hScale).trans (Nat.mul_le_mul_left _ u.minV))
    hs hb hT hDiv hW (fun w hw => Or.inl (hJ w hw)) α hα
  have he := total_error (K := highFarStripProductCap n) hn1 hs
    (fun _ hi => step_le_n hn1 (hs hi)) hT0 hDiv hW' α hα
  have hY : (n : ℝ)^(145/256 : ℝ) ≤ X := sqrt_scale hn1 hScale u.minV
  have hX : 0 ≤ X := by unfold X; positivity
  have hSub : middlePhase u g (highWave n u.V) =
      middlePhase u g (wave n n) - middlePhase u g (wave n u.V) := by
    simp only [middlePhase, highWave_eq hVn, mul_sub, sum_sub_distrib]
  have hDiff (a b c : ℂ) : a - (b-c) = a-b+c := by abel
  rw [group_actual hn1 u g (W := middle u) (fun _ hw => Or.inr (mem_filter.mp hw).2), hSub,
    middle_raw, middle_raw, hDiff]
  refine (norm_add_le ..).trans ((add_le_add he hm).trans ?_)
  change (n : ℝ)^(145/256 : ℝ) * T^5 * L^3 + 50 * Real.sqrt n * V * T^5 * L^6 ≤ 51 * X * T^5 * L^6
  rw [mul_assoc 50 (Real.sqrt n)]
  calc
    _ ≤ X*T^5*L^6 + 50*X*T^5*L^6 := by gcongr; norm_num
    _ = _ := by unfold X; ring

end GoldbachB13Mid.Low
end

#print axioms GoldbachB13Mid.Low.highWave_eq
#print axioms GoldbachB13Mid.Low.early_error
#print axioms GoldbachB13Mid.Low.middle_error
