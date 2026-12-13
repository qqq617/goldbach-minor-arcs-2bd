import BalancedCore

noncomputable section
open Finset
namespace GoldbachCollab.MajorBridge

/-! Two short-factor tests and the exceptional factorizations of D. -/

set_option maxHeartbeats 2500000
variable {x y z w p e q d t u v a j : ℝ}

theorem small_right_product (hb : balancedCore x y z w p e q)
    (hl : 0.023 ≤ t) (hu : t ≤ 0.055) :
    balancedMark x (x+w+t-q) q := by
  apply balanced_mark_range hb
  all_goals obtain ⟨_,_,_,_,_,_,_,_,_,_⟩ := hb
  all_goals linarith

theorem medium_right_product (hb : balancedCore x y z w p e q)
    (hl : 0.103 ≤ t) (hu : t ≤ 0.135) :
    balancedMark x (x+y+t-q) q := by
  apply balanced_mark_range hb
  all_goals obtain ⟨_,_,_,_,_,_,_,_,_,_⟩ := hb
  all_goals linarith

theorem short_product_prefix (hu : t < 0.023)
    (hv : v ≤ 0.023) (hl : 0.023 ≤ t+v) :
    0.023 ≤ t+v ∧ t+v < 0.055 := by
  exact ⟨hl, by linarith⟩

theorem short_product_large (hd : d ≤ 0.1904) (hu : 0.16725 < u)
    (hr : u + v ≤ d) : v < 0.055 := by linarith

theorem short_product_medium_pair (hu : 0.055 < u) (hv : 0.055 < v)
    (ht : 0.055 < t) (hd : u+v+t ≤ 0.1904) :
    0.103 < u+v ∧ u+v < 0.16725 := by
  constructor <;> linarith

theorem short_product_min_count (ht : t < 0.023) (hu : u < 0.103) :
    t+u < 0.16725 := by linarith

theorem short_product_pair_bounds (hd : 0.16725 < t+u+v)
    (hu : t+u < 0.103) (hv : t+v < 0.103)
    (ha : 0 ≤ a) (ha' : a ≤ t) :
    0.06425 < u+a ∧ u+a < 0.103 ∧
    0.06425 < v+(t-a) ∧ v+(t-a) < 0.103 := by
  repeat' apply And.intro
  all_goals linarith

theorem short_product_residual (hd : 0.16725 < d) (hu : d ≤ 0.1904)
    (ha : 0 ≤ a) (ha' : a < 0.023) :
    0.135 < d-a ∧ d-a ≤ 0.1904 := by
  constructor <;> linarith

theorem short_product_joint (hb : balancedCore x y z w p e q)
    (ha : a < 0.023) (hj : j ≤ 0.006) (ht : 0.023 ≤ a+j) :
    balancedMark x (x+w+(a+j)-q) q := by
  exact small_right_product hb ht (by linarith)

theorem short_product_mu_two (g : Finset ℕ) :
    ∑ a ∈ g.powerset, (-2:ℤ)^a.card = (-1:ℤ)^g.card := by
  simpa only [Finset.prod_const, one_pow, mul_one, show (-2:ℤ)+1 = -1 by decide]
    using (Finset.prod_add (fun _ : ℕ => (-2:ℤ)) (fun _ => 1) g).symm

theorem short_product_mu_three (g : Finset ℕ) :
    ∑ a ∈ g.powerset, (-3:ℤ)^a.card * 2^(g \ a).card = (-1:ℤ)^g.card := by
  simpa only [Finset.prod_const, show (-3:ℤ)+2 = -1 by decide]
    using (Finset.prod_add (fun _ : ℕ => (-3:ℤ)) (fun _ => 2) g).symm

theorem short_pair_multiplicity (g : Finset ℕ) :
    -(∑ a ∈ g.powerset, (-2:ℤ)^a.card) +
    2 * (∑ a ∈ g.powerset, (-3:ℤ)^a.card * 2^(g \ a).card)
    = (-1:ℤ)^(g.card + 2) := by
  rw [short_product_mu_two, short_product_mu_three, pow_add]
  ring

end GoldbachCollab.MajorBridge
end
