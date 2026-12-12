import Mathlib.Data.Nat.GCD.Basic
import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-!
Finite steps for 007 and 008. The rational variables in the first group are
exponents. The last group uses the integer divisors themselves.
-/
namespace GoldbachCollab.AdaptiveCutoff

def cap (b e : ℚ) : ℚ := 4/5-2*(b+e)/5
def firstBreak (b e : ℚ) : ℚ := b+cap b e-1
def secondBreak (b e : ℚ) : ℚ := b/2-e

theorem range_of_cap {b e : ℚ} (hb : 111/256 ≤ b) (hb' : b ≤ 1/2)
    (he : 0 ≤ e) (he' : e ≤ 1/16) :
    23/40 ≤ cap b e ∧ cap b e ≤ 401/640 ∧
    9/256 ≤ firstBreak b e ∧ firstBreak b e < b/4 ∧
    firstBreak b e + e + 1/20 ≤ secondBreak b e ∧ secondBreak b e + e = b/2 := by
  unfold firstBreak secondBreak cap
  refine ⟨?_,?_,?_,?_,?_,?_⟩ <;> linarith

theorem choose_beta {b e d η : ℚ} (hc : 23/40 ≤ cap b e)
    (heta : η ≤ 1/320) (hd : η ≤ d/40) :
    4*η ≤ cap b e - max (9/16) (cap b e-d/10) := by
  rcases le_total (9/16) (cap b e-d/10) with h|h
  · rw [max_eq_right h]; linarith
  · rw [max_eq_left h]; linarith

theorem cap_from_product {b e q δ : ℚ} (hp : 5*q+2*(b+e) ≤ 4-δ) :
    q ≤ cap b e-δ/5 := by unfold cap; linarith

theorem free_bounds {b e β η : ℚ} (hb : b ≤ 1/2) (he : e ≤ 1/16)
    (hη : 0 ≤ η) (h : 4*η ≤ cap b e-β) :
    firstBreak b e+e+3*β/2-1 ≤ -6*η ∧ b+e+β/2-1 ≤ -(3/20) := by
  unfold firstBreak
  unfold cap at *
  constructor <;> linarith

theorem group_bounds {b e β η : ℚ} (hb : b ≤ 1/2) (he : e ≤ 1/16)
    (hη : 0 ≤ η) (h : 4*η ≤ cap b e-β) :
    b - firstBreak b e + β - 1 + η ≤ -3*η ∧
    b+e+β-1-secondBreak b e ≤ -3*η := by
  unfold firstBreak secondBreak
  unfold cap at *
  constructor <;> linarith

theorem analytic_margins {b e β η : ℚ} (hb : b ≤ 1/2) (he : e ≤ 1/16)
    (hη : 0 ≤ η) (hη' : η ≤ 1/320) (h : 4*η ≤ cap b e-β) :
    -2+(b+e)+2*β+b/2 ≤ -(3/80) ∧
    -2+7/64+1/4+b+(b+e)+β ≤ -5*η := by
  unfold cap at h
  constructor <;> linarith

def cutoff (a b e σ : ℚ) := 4/5-σ/2-a-2*(b+max e σ)/5

theorem cutoff_bounds {a b e σ : ℚ} (ha : a ≤ 1/4)
    (hb : 0 ≤ b) (hb' : b ≤ 1/2) (he : e ≤ 1/16)
    (hs : 0 ≤ σ) (hs' : σ ≤ 1/100) :
    13/40-σ/2 ≤ cutoff a b e σ ∧ a+cutoff a b e σ < 63/64 ∧
    1/5+σ/2+2*(b+max e σ)/5 ≤ 17/40+σ/2 := by
  unfold cutoff
  rcases le_total e σ with h|h
  · rw [max_eq_right h]
    refine ⟨?_,?_,?_⟩ <;> linarith
  · rw [max_eq_left h]
    refine ⟨?_,?_,?_⟩ <;> linarith

theorem plateau {a b e σ j : ℚ} :
    j ≤ cutoff a b e σ ↔
      b+σ ≤ (4/5-σ/2-a-j)*5/2 ∧ b+e ≤ (4/5-σ/2-a-j)*5/2 := by
  unfold cutoff
  rcases le_total e σ with h|h
  · rw [max_eq_right h]
    constructor
    · intro h1; constructor <;> linarith
    · rintro ⟨h1,h2⟩; linarith
  · rw [max_eq_left h]
    constructor
    · intro h1; constructor <;> linarith
    · rintro ⟨h1,h2⟩; linarith

theorem admissible_product {a b e σ j s q : ℚ}
    (hj : j ≤ cutoff a b e σ) (hs : s ≤ σ/10) (hq : q ≤ a+j+s) :
    5*q+2*(b+e) ≤ 4-2*σ := by
  have ht := (plateau.mp hj).2
  linarith

theorem large_marker {a b e σ p w : ℚ} (he : 0 ≤ e) (hs : 0 ≤ σ)
    (hp : cutoff a b e σ < p) (hw : a+p+w ≤ 1) :
    5*(a+p)+2*(b+e) > 4-9*σ/2 ∧
    w < 1/5+σ/2+2*(b+max e σ)/5 := by
  unfold cutoff at hp
  rcases le_total e σ with h|h
  · rw [max_eq_right h] at *
    constructor <;> linarith
  · rw [max_eq_left h] at *
    constructor <;> linarith

theorem square_root_rule {a b e σ v : ℚ}
    (h : 5*a+4*(b+max e σ) ≤ 3-5*σ) (hv : a+v < 1) :
    v/2 < cutoff a b e σ := by unfold cutoff; linarith

theorem square_root_range {a b e σ : ℚ}
    (ha : a ≤ 3/20-σ) (hb : b ≤ 1/2) (he : e ≤ 1/16) (hs : σ ≤ 1/16) :
    5*a+4*(b+max e σ) ≤ 3-5*σ := by
  rcases le_total e σ with h|h
  · rw [max_eq_right h]; linarith
  · rw [max_eq_left h]; linarith

theorem exact_left_modulus {a s j v : ℕ} (ha : 0 < a) :
    a * Nat.lcm s j ∣ a * v ↔ s ∣ v ∧ j ∣ v := by
  rw [Nat.mul_dvd_mul_iff_left ha]
  exact ⟨fun h => ⟨dvd_trans (Nat.dvd_lcm_left _ _) h,
                   dvd_trans (Nat.dvd_lcm_right _ _) h⟩,
    fun h => Nat.lcm_dvd h.1 h.2⟩

theorem divisor_labels (a s j : ℕ) :
    a ∣ a * Nat.lcm s j ∧ s ∣ a * Nat.lcm s j ∧ j ∣ a * Nat.lcm s j ∧
    a * Nat.lcm s j ∣ a*(s*j) :=
  ⟨dvd_mul_right a _, dvd_mul_of_dvd_right (Nat.dvd_lcm_left _ _) _,
    dvd_mul_of_dvd_right (Nat.dvd_lcm_right _ _) _,
    mul_dvd_mul_left _ (Nat.lcm_dvd (dvd_mul_right _ _) (dvd_mul_left _ _))⟩

theorem plateau_integer {e b B T : ℕ} :
    b*max e B ≤ T ↔ b*B ≤ T ∧ b*e ≤ T := by
  rcases le_total e B with h|h
  · rw [max_eq_right h]
    exact ⟨fun w => ⟨w, (Nat.mul_le_mul_left _ h).trans w⟩, And.left⟩
  · rw [max_eq_left h]
    exact ⟨fun w => ⟨(Nat.mul_le_mul_left _ h).trans w,w⟩, And.right⟩

#print axioms range_of_cap
#print axioms choose_beta
#print axioms cap_from_product
#print axioms free_bounds
#print axioms group_bounds
#print axioms analytic_margins
#print axioms cutoff_bounds
#print axioms plateau
#print axioms admissible_product
#print axioms large_marker
#print axioms square_root_rule
#print axioms square_root_range
#print axioms exact_left_modulus
#print axioms divisor_labels
#print axioms plateau_integer

end GoldbachCollab.AdaptiveCutoff
