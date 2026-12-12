import LowSupport

/-! Linearity of the arithmetic replacement with respect to the outer rows. -/

noncomputable section
open Finset B13BoundedStepProductSavingProof
open scoped Classical
namespace GoldbachB13Mid
namespace Low

def selectZone {n : ℕ} (u : Zone n) (s : Finset Item) : Zone n := { u with
  items := u.items.filter fun i => i ∈ s
  sub := (filter_subset ..).trans u.sub }

theorem zone_fields {n : ℕ} {a b : Zone n}
    (hV : a.V = b.V) (hs : a.items = b.items) (he : a.edge = b.edge) : a = b := by
  cases a
  cases b
  simp only at hV hs he
  subst_vars
  rfl

theorem select_all {n : ℕ} (u : Zone n) {s : Finset Item} (hs : u.items ⊆ s) :
    selectZone u s = u :=
  zone_fields rfl (filter_true_of_mem fun _ hi => hs hi) rfl

theorem highZone_sub {n : ℕ} (hn : 1 ≤ n) : (highZone hn).items ⊆ longPrimeShiftWideItems n := by
  have h : retainedLongPrimeShiftItems n ⊆ longPrimeShiftWideItems n := by
    rw [retainedLongPrimeShiftItems_eq_wide_filter_prime hn]
    exact filter_subset ..
  exact (filter_subset ..).trans ((filter_subset ..).trans h)

theorem selected_short {n : ℕ} (u : Zone n) (s : Finset Item) (g : ℕ) :
    shortGroup (selectZone u s) g = (shortGroup u g).filter fun i => i ∈ s := by
  ext i
  simp only [shortGroup, shortItems, selectZone, mem_filter]
  tauto

theorem selected_early {n : ℕ} (u : Zone n) (s : Finset Item) :
    early (selectZone u s) = early u := rfl

theorem selected_middle {n : ℕ} (u : Zone n) (s : Finset Item) :
    middle (selectZone u s) = middle u := rfl

theorem selected_label {n : ℕ} (u : Zone n) (s : Finset Item) (h x : ℕ) (i : Item) (c : ℕ) :
    realLabel (selectZone u s) h x i c = realLabel u h x i c := rfl

theorem selected_V {n : ℕ} (u : Zone n) (s : Finset Item) : (selectZone u s).V = u.V := rfl

theorem selected_items {n : ℕ} (u : Zone n) (s : Finset Item) :
    (selectZone u s).items = u.items.filter fun i => i ∈ s := rfl

theorem sum_selected_phase (n : ℕ) (s S : Finset Item) (W : Finset ℕ) (α : ℕ → ℝ)
    (β : ℕ → ℕ → Item → ℝ) :
    (∑ i ∈ S, ∑ w ∈ W, α w * ∑ j ∈ Icc 1 ((n - 1)/w),
      ∑ t ∈ s.filter (fun t => t ∈ ({i} : Finset Item)), β w j t) =
    ∑ w ∈ W, α w * ∑ j ∈ Icc 1 ((n - 1)/w), ∑ t ∈ s.filter (fun t => t ∈ S), β w j t := by
  rw [sum_comm]
  refine sum_congr rfl fun w _ => ?_
  rw [← mul_sum, sum_comm]
  refine congrArg (_ * ·) (sum_congr rfl fun j _ => ?_)
  simp only [sum_filter, mem_singleton]
  rw [sum_comm]
  exact sum_congr rfl fun _ _ => by simp

theorem arithmetic_selected {n : ℕ} (u : Zone n) (S : Finset Item) (D : ℕ) :
    (∑ i ∈ S, arithmeticSum (selectZone u {i}) D) = arithmeticSum (selectZone u S) D := by
  unfold arithmeticSum
  rw [sum_comm]
  refine sum_congr rfl fun g _ => ?_
  rw [sum_add_distrib, sum_add_distrib]
  refine congrArg₂ (· + ·) (congrArg₂ (· + ·) ?_ ?_) ?_
  · simp only [earlyReal, selected_early, selected_short]
    exact sum_selected_phase n (shortGroup u g) S (early u) (realRemote n g)
      (fun w j i => (if gate n i w then realItem i else 0) * arithmeticKernel n D w i j)
  · simp only [middleReal, selected_middle, selected_short, selected_V]
    exact sum_selected_phase n (shortGroup u g) S (middle u) (realRemote n g)
      (fun w j i => (if highFarStripProductCap n < w * itemStep i then realItem i else 0) *
        arithmeticKernel n u.V j i w)
  · simp only [lateReal, selected_label, selected_items, selected_V]
    exact sum_selected_phase n u.items S (cGroup n g) (fun c => typeIIFixedConvolutionCoefficient n c)
      (fun c x i => realLabel u g x i c * arithmeticKernel n u.V x i c)

end Low

def arithmeticOn (n : ℕ) (s : Finset (ℕ × ℕ)) : ℝ :=
  if hn : 1 ≤ n then Low.arithmeticSum (Low.selectZone (Low.highZone hn) s) (modeCap n) else 0

def arithmeticItem (n : ℕ) (i : ℕ × ℕ) : ℝ := arithmeticOn n {i}

theorem arithmeticOn_singletons (n : ℕ) (s : Finset (ℕ × ℕ)) :
    ∑ i ∈ s, arithmeticItem n i = arithmeticOn n s := by
  by_cases hn : 1 ≤ n
  · simp only [arithmeticItem, arithmeticOn, dite_eq_left hn, Low.arithmetic_selected]
  · simp [arithmeticItem, arithmeticOn, hn]

theorem arithmeticRows_eq_sum (n : ℕ) :
    arithmeticRows n = ∑ i ∈ longPrimeShiftWideItems n, arithmeticItem n i := by
  rw [arithmeticOn_singletons]
  by_cases hn : 1 ≤ n
  · simp only [arithmeticRows, arithmeticOn, dite_eq_left hn, Low.select_all _ (Low.highZone_sub hn)]
  · simp [arithmeticRows, arithmeticOn, hn]

theorem arithmeticItem_zero {n : ℕ} (hn : 1 ≤ n) {i : ℕ × ℕ} (hi : i ∉ (Low.highZone hn).items) :
    arithmeticItem n i = 0 := by
  have he : (Low.selectZone (Low.highZone hn) {i}).items = ∅ := by
    ext t
    simp only [Low.selected_items, mem_filter, mem_singleton, notMem_empty, iff_false]
    exact fun h => hi (h.2 ▸ h.1)
  rw [arithmeticItem, arithmeticOn, dite_eq_left hn]
  simp [Low.arithmeticSum, Low.earlyReal, Low.middleReal, Low.lateReal, Low.shortGroup, Low.shortItems, he]

end GoldbachB13Mid
end

#print axioms GoldbachB13Mid.arithmeticOn_singletons
#print axioms GoldbachB13Mid.arithmeticRows_eq_sum
#print axioms GoldbachB13Mid.arithmeticItem_zero
