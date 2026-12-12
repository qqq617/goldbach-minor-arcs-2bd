import LowTailFinal

/-!
The original remote rectangle was removed only up to the old modulus cap.
Handle it by the difference of two open lower tails on exactly those rows.
-/

noncomputable section
open Finset Filter
open B13BilateralVaughanReductionProof DyadicMixedB4EnergyTail
open scoped Classical
namespace GoldbachB13Mid

/-- The exact remaining sum on any chosen set of outer rows. -/
def remainingOn (n : ℕ) (s : Finset (ℕ × ℕ)) : ℂ :=
  longPrimeShiftReciprocalWindowRows n s (longPrimeShiftWideRemainingKeep n) 0 (n-1)

namespace Low

theorem clip (n : ℕ) (s : Finset Item) (keep : Item → ℕ → ℕ → Prop) (P : Item → Prop)
    [DecidablePred P] :
    longPrimeShiftReciprocalWindowRows n (s.filter P) keep 0 (n-1) =
      longPrimeShiftReciprocalWindowRows n s (fun i a c => keep i a c ∧ P i) 0 (n-1) := by
  unfold longPrimeShiftReciprocalWindowRows
  rw [sum_filter]
  refine sum_congr rfl fun i _ => ?_
  by_cases h : P i <;> simp [h]

def baseZone {n : ℕ} (u : Zone n) : Zone n := {u with
  edge := floorPow n (11/12 : ℝ)
  above := le_rfl }

def oldZone {n : ℕ} (u : Zone n) (z : ℕ) (hz : floorPow n (11/12 : ℝ) ≤ z) : Zone n := {u with
  items := u.items.filter fun i => itemStep i ≤ longPrimeShiftRemoteModulusCap n
  edge := z
  sub := (filter_subset ..).trans u.sub
  above := hz }

def loZone {n : ℕ} (hn : 1 ≤ n) (u : Zone n) : Zone n :=
  oldZone u (longPrimeShiftRemoteLower n) (floorPow_mono hn (by norm_num))

def hiZone {n : ℕ} (hn : 1 ≤ n) (u : Zone n) : Zone n :=
  oldZone u (longPrimeShiftRemoteUpper n) (floorPow_mono hn (by norm_num))

def allPrime {n : ℕ} (u : Zone n) : ℂ :=
  longPrimeShiftReciprocalWindowRows n u.items (longPrimeShiftLargeProduct n) 0 (n-1)

theorem split_all {n : ℕ} (u : Zone n) :
    allPrime u = shortPrime u + tailPrime (baseZone u) := by
  have h := reciprocal_window_partition n u.items (longPrimeShiftLargeProduct n)
    (fun _ a c => a*c ≤ floorPow n (11/12 : ℝ)) 0 (n-1)
  simp only [not_le] at h
  exact h

set_option maxHeartbeats 1200000 in
theorem exact_split {n : ℕ} (hn : 1 ≤ n) (u : Zone n) :
    remainingOn n u.items + tailPrime (loZone hn u) =
      allPrime u + tailPrime (hiZone hn u) := by
  have hLU : longPrimeShiftRemoteLower n ≤ longPrimeShiftRemoteUpper n :=
    floorPow_mono hn (by norm_num)
  unfold remainingOn tailPrime allPrime
  simp only [loZone, hiZone, oldZone, clip, tailKeep]
  unfold longPrimeShiftReciprocalWindowRows
  rw [← sum_add_distrib, ← sum_add_distrib]
  refine sum_congr rfl fun i hi => ?_
  rw [← mul_add, ← mul_add, ← sum_add_distrib, ← sum_add_distrib]
  apply congrArg (itemCoefficient i * ·)
  refine sum_congr rfl fun a _ => ?_
  rw [← mul_add, ← mul_add]
  apply congrArg (leftDivisorWeight n a * ·)
  simp only [sum_filter, ← sum_add_distrib]
  refine sum_congr rfl fun c hc => ?_
  have hco : i.1.Coprime (a*c) := (largeStepItem_data (u.sub hi)).1.2.2.1.coprime_iff_not_dvd.mpr
    (mem_filter.mp hc).2.2.2
  have hEQ : longPrimeShiftWideRemainingKeep n i a c ↔ longPrimeShiftRemainingLargeProduct n i a c :=
    ⟨fun h => h.1, fun h => ⟨h, hco⟩⟩
  simp only [hEQ, longPrimeShiftRemainingLargeProduct, mem_Ioc]
  by_cases hv : itemStep i ≤ longPrimeShiftRemoteModulusCap n
  · by_cases h₁ : longPrimeShiftRemoteLower n < a*c
    · by_cases h₂ : longPrimeShiftRemoteUpper n < a*c
      · simp [hv, h₁, h₂, not_le.mpr h₂]
      · simp [hv, h₁, h₂, le_of_not_gt h₂]
    · have h₂ := not_lt.mpr ((le_of_not_gt h₁).trans hLU)
      simp [hv, h₁, h₂]
  · simp [hv]

theorem remaining_bound {n : ℕ} (hn : 2 ≤ n) (hScale : (2 : ℝ) ≤ (n : ℝ)^(1/1024 : ℝ))
    (u : Zone n) (hCap : Bounded u) {T : ℝ} (hT : 1 ≤ T) (hDiv : ∀ m ≤ n, (m.divisors.card : ℝ) ≤ T) :
    ‖remainingOn n u.items‖ ≤ 174 * (Real.sqrt n * u.V) * T^6 * (logBudget n)^6 := by
  have hn1 : 1 ≤ n := by omega
  have hs := prime_bound hn hScale u hCap hT hDiv
  have ht := tail_prime_bound hn hScale (baseZone u) hCap hT hDiv
  have hl := tail_prime_bound hn hScale (loZone hn1 u)
    (fun i hi => hCap i (mem_filter.mp hi).1) hT hDiv
  have hu := tail_prime_bound hn hScale (hiZone hn1 u)
    (fun i hi => hCap i (mem_filter.mp hi).1) hT hDiv
  rw [eq_sub_of_add_eq (exact_split hn1 u), split_all]
  refine (norm_sub_le ..).trans ((add_le_add ((norm_add_le ..).trans
    (add_le_add ((norm_add_le ..).trans (add_le_add hs ht)) hu)) hl).trans_eq ?_)
  simp only [baseZone, loZone, hiZone, oldZone]
  ring

theorem retained_sub (n : ℕ) : retainedLongPrimeShiftItems n ⊆ largeStepItems n :=
  (filter_subset ..).trans (filter_subset ..)

end Low

/-- Uniform in the subset. The retained prime rows occur with their original
weights and with the exact remote rectangle deleted from the summation. -/
theorem remainingOn_retained_le {n V : ℕ} (hn : 2 ≤ n)
    (hScale : (2 : ℝ) ≤ (n : ℝ)^(1/1024 : ℝ))
    (hMin : longPrimeShiftRemoteModulusCap n ≤ V) (hMax : V ≤ floorPow n (1/2 : ℝ))
    {T : ℝ} (hT : 1 ≤ T) (hDiv : ∀ m ≤ n, (m.divisors.card : ℝ) ≤ T)
    {s : Finset (ℕ × ℕ)} (hs : s ⊆ retainedLongPrimeShiftItems n)
    (hv : ∀ i ∈ s, itemStep i ≤ V) :
    ‖remainingOn n s‖ ≤ 174 * (Real.sqrt n * V) * T^6 * (logBudget n)^6 :=
  Low.remaining_bound hn hScale ⟨V, s, _, hMin, hMax, hs.trans (Low.retained_sub n), le_rfl⟩ hv hT hDiv

/-- Uniform in all subsets of the actual wide rows, including composite first coordinates. -/
theorem remainingOn_wide_le {n V : ℕ} (hn : 2 ≤ n)
    (hScale : (2 : ℝ) ≤ (n : ℝ)^(1/1024 : ℝ))
    (hMin : longPrimeShiftRemoteModulusCap n ≤ V) (hMax : V ≤ floorPow n (1/2 : ℝ))
    {T : ℝ} (hT : 1 ≤ T) (hDiv : ∀ m ≤ n, (m.divisors.card : ℝ) ≤ T)
    {s : Finset (ℕ × ℕ)} (hs : s ⊆ longPrimeShiftWideItems n)
    (hv : ∀ i ∈ s, itemStep i ≤ V) :
    ‖remainingOn n s‖ ≤ 10 * (n : ℝ)^(209/256 : ℝ) * T^5 * (logBudget n)^3 +
      174 * (Real.sqrt n * V) * T^6 * (logBudget n)^6 := by
  let P (i : ℕ × ℕ) := i ∈ s
  let S := (retainedLongPrimeShiftItems n).filter P
  have hP : (longPrimeShiftWideItems n).filter P = s := by
    ext i
    exact mem_filter.trans ⟨fun h => h.2, fun h => ⟨hs h, h⟩⟩
  have hW := norm_longPrimeShiftReciprocalWindowRows_wide_sub_prime_le hn
    (fun i a c => longPrimeShiftWideRemainingKeep n i a c ∧ P i)
    (zero_le_one.trans hT) hDiv
  rw [← Low.clip, ← Low.clip, hP] at hW
  have hR := remainingOn_retained_le hn hScale hMin hMax hT hDiv
    (show S ⊆ retainedLongPrimeShiftItems n from filter_subset ..)
    (fun i hi => hv i (mem_filter.mp hi).2)
  exact (norm_le_norm_sub_add _ (remainingOn n S)).trans (add_le_add hW hR)

end GoldbachB13Mid
end

#print axioms GoldbachB13Mid.Low.exact_split
#print axioms GoldbachB13Mid.remainingOn_wide_le
