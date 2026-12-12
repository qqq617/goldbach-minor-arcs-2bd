import BridgeFinal

/-! Note 288. A signed comparison suffices. No analytic estimate is assumed
in the equivalence of the two possible error terms below. -/
open GoldbachB13Mid GoldbachCollab.Moments.A19

namespace GoldbachCollab.MajorBridge

theorem small_iff_of_difference {f g : ℕ → ℂ}
    (hd : smallOnEven (fun A => f A - g A)) :
    smallOnEven f ↔ smallOnEven g := by
  constructor
  · intro hf
    simpa only [sub_sub_cancel] using small_sub hf hd
  · intro hg
    simpa only [sub_add_cancel] using small_add hd hg

theorem prime_difference_iff_combined :
    smallOnEven (fun A => aggregate original A - aggregate primeRow A) ↔
    smallOnEven (fun A => aggregate small A + aggregate middle A) := by
  apply small_iff_of_difference
  intro ε hε
  obtain ⟨N, hN⟩ := exceptional_small ε hε
  refine ⟨max 1 N, fun A hA he => ?_⟩
  simpa only [exact_split (le_of_max_le_left hA), add_sub_cancel_right, add_sub_cancel_left]
    using hN A (le_of_max_le_right hA) he

theorem two_bd_iff_primeRow_of_difference
    (hd : smallOnEven (fun A => aggregate original A - aggregate primeRow A)) :
    receiptStatement ↔ smallOnEven (aggregate primeRow) :=
  two_bd_iff_a19f.trans (target_def.trans (small_iff_of_difference hd))

#print axioms small_iff_of_difference
#print axioms prime_difference_iff_combined
#print axioms two_bd_iff_primeRow_of_difference

end GoldbachCollab.MajorBridge
