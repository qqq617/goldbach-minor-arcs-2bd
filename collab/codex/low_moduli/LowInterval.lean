import LowRows

/-! Simultaneous interval completion for the two product inequalities.
The interval indicator is a local variant of B13BoundedStepProductSaving,
lines 3001–3029. The Fourier bounds are imported unchanged. -/

noncomputable section
open Finset B13BoundedStepProductSavingProof
open B13BilateralVaughanReductionProof.DyadicMixedB4EnergyTail
open scoped Classical
namespace GoldbachB13Mid.Low

private theorem indicator_eq_interval_residue_count {p : ℕ} [NeZero p] {a b j : ℤ}
    (ha : 0 ≤ a) (hb : b ≤ p) (hj : j ∈ Ioc (0 : ℤ) (p : ℤ)) :
    (if a < j ∧ j ≤ b then (1 : ℂ) else 0) =
        (intIntervalResidueCount p a b (j : ZMod p) : ℂ) := by
  have matching : ((Ioc a b).filter fun t : ℤ => (t : ZMod p) = (j : ZMod p)) =
      (Ioc a b).filter (fun t => t = j) := by
    ext t
    simp only [mem_filter]
    refine and_congr_right fun ht => ?_
    refine ⟨fun eq => ?_,fun eq => by rw [eq]⟩
    have tr := mem_Ioc.mp ht
    have tRange : t ∈ Ioc (0 : ℤ) (p : ℤ) :=
      mem_Ioc.mpr ⟨lt_of_le_of_lt ha tr.1,tr.2.trans hb⟩
    exact int_cast_injOn_Ioc_zero tRange hj eq
  unfold intIntervalResidueCount
  rw [matching]
  by_cases inside : j ∈ Ioc a b
  · have eq : ((Ioc a b).filter (fun t => t = j)) = {j} := by
      ext t
      simp only [mem_filter,mem_singleton]
      exact ⟨And.right,fun e => ⟨e.symm ▸ inside,e⟩⟩
    rw [eq]
    simp [(mem_Ioc.mp inside).1,(mem_Ioc.mp inside).2]
  · have eq : ((Ioc a b).filter (fun t => t = j)) = ∅ := by
      apply eq_empty_iff_forall_notMem.mpr
      intro t ht
      exact inside ((mem_filter.mp ht).2 ▸ (mem_filter.mp ht).1)
    rw [eq]
    simp only [card_empty,Nat.cast_zero,ite_eq_right (mt mem_Ioc.mpr inside)]

abbrev Freq (n : ℕ) := ZMod (n+1)

def phase {n : ℕ} (h : Freq n) (w : ℕ) : ℂ :=
  ZMod.stdAddChar (-(h * (w : Freq n)))

def major {n : ℕ} (h : Freq n) : ℝ :=
  if h = 0 then 1 else 1/(2*(min h.val (n+1-h.val) : ℕ) : ℝ)

def intervalHat {n : ℕ} (a b : ℕ) (h : Freq n) : ℂ :=
  if h = 0 then (((b : ℤ)-(min a b : ℕ) : ℤ) : ℂ) / ((n+1 : ℕ) : ℂ)
  else intIntervalFourierCoefficient (n+1) (min a b : ℕ) b h

theorem split_zero {G : Type*} [AddCommMonoid G] {n : ℕ} (f : Freq n → G) :
    (∑ h, f h) = f 0 + ∑ h ∈ (univ : Finset (Freq n)).filter (fun h => h ≠ 0), f h := by
  rw [← sum_filter_add_sum_filter_not univ (fun h : Freq n => h = 0) f]
  simp only [filter_eq', mem_univ, ↓reduceIte, sum_singleton, ne_eq]

theorem major_nonneg {n : ℕ} (h : Freq n) : 0 ≤ major h := by
  unfold major
  split <;> positivity

theorem major_sum (n : ℕ) : (∑ h : Freq n, major h) ≤ 2 * logBudget n := by
  rw [split_zero]
  have hOne : major (0 : Freq n) = 1 := by simp [major]
  rw [hOne]
  have hLog : 1 + Real.log (↑(n+1 : ℕ) : ℝ) ≤ logBudget n := by
    unfold logBudget
    exact add_le_add le_rfl (Real.log_le_log (by positivity) (by push_cast; linarith))
  have hL : 1 ≤ logBudget n := one_le_logBudget n
  refine (add_le_add hL ((le_trans ?_ (sum_inv_min_val_le (n+1))).trans hLog)).trans_eq (by ring)
  exact le_of_eq (sum_congr rfl fun h hh => ite_eq_right (mem_filter.mp hh).2)

theorem norm_intervalHat {n a b : ℕ} (hb : b ≤ n) (h : Freq n) :
    ‖intervalHat a b h‖ ≤ major h := by
  by_cases hh : h = 0
  · simp only [intervalHat, major, ite_eq_left hh, norm_div, Complex.norm_intCast,
      Complex.norm_natCast]
    rw [div_le_iff₀ (by positivity : (0 : ℝ) < (n+1 : ℕ)), one_mul]
    have h : |(b : ℤ)-(min a b : ℕ)| ≤ (↑(n+1 : ℕ) : ℤ) := by
      rw [abs_le]
      constructor <;> omega
    exact_mod_cast h
  · rw [intervalHat, major, ite_eq_right hh, ite_eq_right hh]
    exact norm_int_interval_fourier_coefficient_le _ _ _ hh

theorem interval_expand {n a b w : ℕ} (hb : b ≤ n) (hw : w ∈ Icc 1 n) :
    (if a < w ∧ w ≤ b then (1 : ℂ) else 0) =
      ∑ h : Freq n, phase h w * intervalHat a b h := by
  have ha' : (0 : ℤ) ≤ (min a b : ℕ) := by omega
  have hb' : (b : ℤ) ≤ (↑(n+1 : ℕ) : ℤ) := by omega
  have hw' : (w : ℤ) ∈ Ioc (0 : ℤ) (↑(n+1 : ℕ) : ℤ) := by
    obtain ⟨hw1, hwn⟩ := mem_Icc.mp hw
    exact mem_Ioc.mpr ⟨by omega, by omega⟩
  have hab : (↑(min a b : ℕ) : ℤ) ≤ (b : ℤ) := by omega
  have hI : (a < w ∧ w ≤ b) ↔ ((↑(min a b : ℕ) : ℤ) < w ∧ (w : ℤ) ≤ b) := by omega
  rw [if_congr hI rfl rfl, indicator_eq_interval_residue_count ha' hb' hw',
    int_interval_residue_count_fourier _ hab, split_zero]
  rw [Int.cast_natCast]
  have hZero : phase (0 : Freq n) w = 1 := by simp [phase]
  rw [hZero, one_mul]
  refine congrArg₂ (· + ·) (by simp [intervalHat]) ?_
  refine sum_congr rfl fun h hh => ?_
  rw [intervalHat, ite_eq_right (mem_filter.mp hh).2]
  rfl

end GoldbachB13Mid.Low
end

#print axioms GoldbachB13Mid.Low.interval_expand
#print axioms GoldbachB13Mid.Low.major_sum
