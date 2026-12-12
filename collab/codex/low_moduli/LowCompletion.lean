import LowEnergy
import LowInterval

/-! Both hyperbolic inequalities inside one sharply cut interval. -/

noncomputable section
open Finset
open B13BilateralVaughanReductionProof.DyadicMixedB4EnergyTail
open scoped Classical

namespace GoldbachB13Mid.Low

def modelPoint (n V K : ℕ) (s : Finset Item) (w j : ℕ) : ℂ :=
  ∑ i ∈ s, if K < w * itemStep i then itemCoefficient i * wave n V j i w else 0

def cutPoint (n V K : ℕ) (s : Finset Item) (w j : ℕ) : ℂ :=
  ∑ i ∈ s, if K / itemStep i < w ∧ w ≤ (n-1)/j then
    itemCoefficient i * wave n V j i w else 0

def twist (n K : ℕ) (k : Freq n) (j : ℕ) (i : Item) : ℂ :=
  itemCoefficient i * intervalHat (K / itemStep i) ((n-1)/j) k

def supported (W : Finset ℕ) (α : ℕ → ℂ) (w : ℕ) : ℂ :=
  if w ∈ W then α w else 0

def pieceSum (n V K R J : ℕ) (s : Finset Item) (W : Finset ℕ) (α : ℕ → ℂ)
    (k : Freq n) : ℂ :=
  ∑ w ∈ Ico 1 (1+R), (supported W α w * phase k w) *
    ∑ j ∈ Icc 1 J, ∑ i ∈ s, twist n K k j i * wave n V j i w

theorem cut_expand {n V K R J : ℕ} {W : Finset ℕ} (hR : R ≤ n) (hW : W ⊆ Icc 1 R)
    (s : Finset Item) (α : ℕ → ℂ) :
    (∑ w ∈ W, α w * ∑ j ∈ Icc 1 J, cutPoint n V K s w j) =
      ∑ k : Freq n, pieceSum n V K R J s W α k := by
  have hI : W ⊆ Ico 1 (1+R) := by
    intro w hw
    obtain ⟨hw1, hwR⟩ := mem_Icc.mp (hW hw)
    exact mem_Ico.mpr ⟨hw1, by omega⟩
  unfold pieceSum
  conv_rhs => rw [sum_comm]
  refine Eq.trans ?_ (sum_subset hI (fun w _ hw => by simp [supported, hw]))
  refine sum_congr rfl fun w hw => ?_
  have hw' : w ∈ Icc 1 n := (hW.trans (Icc_subset_Icc_right hR)) hw
  simp only [cutPoint, supported, ite_eq_left hw, mul_sum]
  conv_rhs => rw [sum_comm]
  refine sum_congr rfl fun j _ => ?_
  conv_rhs => rw [sum_comm]
  refine sum_congr rfl fun i _ => ?_
  let P := K/itemStep i < w ∧ w ≤ (n-1)/j
  have he := interval_expand (a := K/itemStep i) ((Nat.div_le_self (n-1) j).trans (Nat.sub_le ..)) hw'
  have hInd : (if P then itemCoefficient i * wave n V j i w else 0) =
      (if P then (1 : ℂ) else 0) * (itemCoefficient i * wave n V j i w) := by
    by_cases h : P <;> simp [h]
  dsimp only [P] at hInd
  rw [hInd, he, sum_mul, mul_sum]
  exact sum_congr rfl fun k _ => by unfold twist; ring

theorem z_square {n R : ℕ} {W : Finset ℕ} (hW : W ⊆ Icc 1 R)
    (k : Freq n) (α : ℕ → ℂ) {A : ℝ} (hα : ∀ w ∈ W, ‖α w‖ ≤ A) :
    (∑ w ∈ Ico 1 (1+R), ‖supported W α w * phase k w‖^2) ≤ W.card * A^2 := by
  have hI : W ⊆ Ico 1 (1+R) := by
    intro w hw
    obtain ⟨hw1, hwR⟩ := mem_Icc.mp (hW hw)
    exact mem_Ico.mpr ⟨hw1, by omega⟩
  rw [← sum_subset hI (fun w _ hw => by simp [supported, hw])]
  calc
    _ ≤ ∑ _w ∈ W, A^2 := by
      refine sum_le_sum fun w hw => ?_
      rw [norm_mul, supported, ite_eq_left hw, phase,
        B13BoundedStepProductSavingProof.norm_stdAddChar_eq_one, mul_one]
      exact pow_le_pow_left₀ (norm_nonneg _) (hα w hw) 2
    _ = _ := by rw [sum_const, nsmul_eq_mul]

theorem completed_block {n V K R J B : ℕ} (hn : 1 ≤ n) (hRn : R ≤ n) (hVn : V ≤ n)
    (hJ : J ≤ V) (hB : 0 < B) (hv : 0 < V) (hR : R ≤ B*V)
    {s : Finset Item} (hs : s ⊆ largeStepItems n)
    (hb : ∀ i ∈ s, B ≤ i.1)
    {T : ℝ} (hT : 1 ≤ T) (hDiv : ∀ m ≤ n, (m.divisors.card : ℝ) ≤ T)
    {W : Finset ℕ} (hW : W ⊆ Icc 1 R) (hMass : J*W.card ≤ n)
    (α : ℕ → ℂ) (hα : ∀ w ∈ W, ‖α w‖ ≤ T^3 * logBudget n) :
    ‖∑ w ∈ W, α w * ∑ j ∈ Icc 1 J, cutPoint n V K s w j‖ ≤
      10 * Real.sqrt n * V * T^5 * (logBudget n)^5 := by
  let L := logBudget n
  have hL : 1 ≤ L := one_le_logBudget n
  have hL0 := zero_le_one.trans hL
  have hT0 := zero_le_one.trans hT
  have hJDiv (j : ℕ) (hj : j ∈ Icc 1 J) := hDiv j (((mem_Icc.mp hj).2.trans hJ).trans hVn)
  let C := 5 * Real.sqrt n * V * T^5 * L^4
  have hC : 0 ≤ C := by unfold C; positivity
  have hEach (k : Freq n) : ‖pieceSum n V K R J s W α k‖ ≤ C * major k := by
    let M := major k
    have hM : 0 ≤ M := major_nonneg k
    have hβ (j : ℕ) (_ : j ∈ Icc 1 J) (i : Item) (hi : i ∈ s) :
        ‖twist n K k j i‖ ≤ L*M := by
      unfold twist
      rw [norm_mul]
      exact mul_le_mul (item_norm hn (hs hi))
        (norm_intervalHat ((Nat.div_le_self ..).trans (Nat.sub_le ..)) k) (norm_nonneg _) hL0
    have hS := wave_sieve hn hJ hB hv hR hs hVn hb hL (harmonic_n hn) hT (hDiv n le_rfl) hJDiv
      (mul_nonneg hL0 hM) (twist n K k) hβ (fun w => supported W α w * phase k w)
    have hZ := z_square hW k α hα
    have hMassR : (J : ℝ) * W.card ≤ n := by exact_mod_cast hMass
    apply le_of_sq_le_sq _ (mul_nonneg hC hM)
    refine hS.trans ?_
    calc
      _ ≤ 20 * J * (V : ℝ)^2 * (L*M)^2 * T^3 * L^4 * (W.card * (T^3*L)^2) :=
        mul_le_mul_of_nonneg_left hZ (by positivity)
      _ = 20 * ((J : ℝ) * W.card) * (V : ℝ)^2 * T^9 * L^8 * M^2 := by ring
      _ ≤ 25 * (n : ℝ) * (V : ℝ)^2 * T^10 * L^8 * M^2 := by gcongr <;> norm_num
      _ = (C*M)^2 := by
        unfold C
        simp only [mul_pow, Real.sq_sqrt (Nat.cast_nonneg n)]
        ring
  rw [cut_expand hRn hW]
  refine (norm_sum_le ..).trans ((sum_le_sum fun k _ => hEach k).trans ?_)
  rw [← mul_sum]
  exact (mul_le_mul_of_nonneg_left (major_sum n) hC).trans_eq (by unfold C L; ring)

/-- No endpoint displacement. The two inequalities in cutPoint give exactly the
original inner sum as soon as the block ceiling covers its support. -/
theorem cut_eq_model {n V K J w : ℕ} (hw : 0 < w) (hnK : n ≤ K)
    (hJ : min V ((n-1)/w) ≤ J)
    {s : Finset Item} (hs : s ⊆ largeStepItems n) (hV : (n-1)/w ≤ V ∨ ∀ i ∈ s, itemStep i ≤ V) :
    (∑ j ∈ Icc 1 J, cutPoint n V K s w j) =
      ∑ j ∈ Icc 1 ((n-1)/w), modelPoint n V K s w j := by
  let U := (n-1)/w
  have hEq (j : ℕ) (hj : j ∈ Icc 1 J) :
      cutPoint n V K s w j = if j ≤ U then modelPoint n V K s w j else 0 := by
    have hww : w ≤ (n-1)/j ↔ j ≤ U := by
      unfold U
      rw [Nat.le_div_iff_mul_le (mem_Icc.mp hj).1, Nat.le_div_iff_mul_le hw, Nat.mul_comm]
    by_cases h : j ≤ U
    · rw [ite_eq_left h]
      refine sum_congr rfl fun i hi => ?_
      simp only [Nat.div_lt_iff_lt_mul (largeStepItem_positive (hs hi)), hww, h, and_true]
    · rw [ite_eq_right h]
      exact sum_eq_zero fun i hi => by simp [hww, h]
  rw [sum_congr rfl hEq, ← sum_filter]
  refine sum_subset ?_ ?_
  · intro j hj
    exact mem_Icc.mpr ⟨(mem_Icc.mp (mem_filter.mp hj).1).1, (mem_filter.mp hj).2⟩
  · intro j hj hNot
    have hju : j ≤ U := (mem_Icc.mp hj).2
    have hVj : V < j := by
      by_contra! h
      exact hNot (mem_filter.mpr ⟨mem_Icc.mpr ⟨(mem_Icc.mp hj).1,
        (le_min h hju).trans hJ⟩, hju⟩)
    have hMod := hV.resolve_left (fun h => hVj.not_ge (hju.trans h))
    refine sum_eq_zero fun i hi => ?_
    have hSmall : w * itemStep i ≤ K := by
      calc
        _ ≤ w*j := Nat.mul_le_mul_left _ ((hMod i hi).trans hVj.le)
        _ ≤ n-1 := by rw [Nat.mul_comm]; exact (Nat.le_div_iff_mul_le hw).mp hju
        _ ≤ K := (Nat.sub_le ..).trans hnK
    exact ite_eq_right (not_lt.mpr hSmall)

end GoldbachB13Mid.Low
end

#print axioms GoldbachB13Mid.Low.completed_block
#print axioms GoldbachB13Mid.Low.cut_eq_model
