import LowDual

/-! Linear congruence collisions with no restriction J < p. -/

noncomputable section
open Finset Conjectures.Goldbach.AnalyticLargeSieve_aux
open scoped Classical
namespace GoldbachB13Mid.Low

theorem collision_card {q : ℕ} [NeZero q] (n J : ℕ) (x : ZMod q) :
    (((Icc 1 J).filter (fun j : ℕ => x * j = (n : ZMod q))).card : ℝ) ≤
      (J : ℝ) * (q.gcd n : ℝ) / q + 1 := by
  let S := (Icc 1 J).filter (fun j : ℕ => x * j = (n : ZMod q))
  have hq : 0 < q := NeZero.pos q
  let m := q / q.gcd n
  have hg : 0 < q.gcd n := Nat.gcd_pos_of_pos_left n hq
  have hm : 0 < m := Nat.div_pos (Nat.le_of_dvd hq (Nat.gcd_dvd_left q n)) hg
  let : NeZero m := ⟨hm.ne'⟩
  by_cases hS : S.Nonempty
  · obtain ⟨k, hk⟩ := hS
    have hSub : S ⊆ (Ioc 0 J).filter (fun j : ℕ => (j : ZMod m) = (k : ZMod m)) := by
      intro j hj
      obtain ⟨hjI, hjn⟩ := mem_filter.mp hj
      have hkn : x * k = (n : ZMod q) := (mem_filter.mp hk).2
      have h : Nat.ModEq q (j*n) (k*n) := by
        rw [← ZMod.natCast_eq_natCast_iff, Nat.cast_mul, Nat.cast_mul]
        calc
          _ = (j : ZMod q) * (x*k) := by rw [hkn]
          _ = (k : ZMod q) * (x*j) := by ring
          _ = _ := by rw [hjn]
      exact mem_filter.mpr ⟨mem_Ioc.mpr (mem_Icc.mp hjI),
        (ZMod.natCast_eq_natCast_iff j k m).mpr (h.cancel_right_div_gcd hq)⟩
    have hCard : S.card ≤ J/m + 1 := by
      refine (card_le_card hSub).trans ?_
      rw [card_residue_Ioc_eq_range, Nat.sub_zero]
      exact (card_residue_range_bounds _ _).2
    have hR : (0 : ℝ) < q := by exact_mod_cast hq
    have hMul : (J/m) * q ≤ J * q.gcd n := by
      calc
        _ = (J/m) * (m * q.gcd n) := by
          rw [show m * q.gcd n = q from Nat.div_mul_cancel (Nat.gcd_dvd_left q n)]
        _ ≤ _ := by rw [← Nat.mul_assoc]; exact Nat.mul_le_mul_right _ (Nat.div_mul_le_self J m)
    refine (show (S.card : ℝ) ≤ (J/m : ℕ) + (1:ℝ) by exact_mod_cast hCard).trans ?_
    exact add_le_add ((le_div_iff₀ hR).mpr (by exact_mod_cast hMul)) le_rfl
  · change (S.card : ℝ) ≤ _
    rw [not_nonempty_iff_eq_empty.mp hS, card_empty, Nat.cast_zero]
    positivity

theorem fiber_square {q : ℕ} [NeZero q] {J n : ℕ} {D : ℝ}
    (f : ℕ → ZMod q → ℂ)
    (hs : ∀ j ∈ Icc 1 J, ∀ x, f j x ≠ 0 → x * j = (n : ZMod q))
    (hm : ∀ j ∈ Icc 1 J, (∑ x, ‖f j x‖) ≤ D) :
    (∑ x : ZMod q, ‖∑ j ∈ Icc 1 J, f j x‖^2) ≤
      ((J : ℝ) * (q.gcd n : ℝ) / q + 1) * (J * D^2) := by
  let C := (J : ℝ) * (q.gcd n : ℝ) / q + 1
  let I := Icc 1 J
  have hC : 0 ≤ C := by unfold C; positivity
  have hCol (x : ZMod q) : ‖∑ j ∈ I, f j x‖^2 ≤ C * ∑ j ∈ I, ‖f j x‖^2 := by
    let S := I.filter (fun j : ℕ => x * j = (n : ZMod q))
    have hEq : (∑ j ∈ I, f j x) = ∑ j ∈ S, f j x := by
      refine (sum_subset (filter_subset _ _) ?_).symm
      intro j hj hjs
      by_contra h
      exact hjs (mem_filter.mpr ⟨hj, hs j hj x h⟩)
    have hCS := sum_mul_sq_le_sq_mul_sq S (fun _ => (1 : ℝ)) (fun j => ‖f j x‖)
    simp only [one_mul, one_pow, sum_const, nsmul_eq_mul, mul_one] at hCS
    rw [hEq]
    refine (pow_le_pow_left₀ (norm_nonneg _) (norm_sum_le ..) 2).trans (hCS.trans ?_)
    exact mul_le_mul (collision_card n J x)
      (sum_le_sum_of_subset_of_nonneg (filter_subset _ _) fun _ _ _ => sq_nonneg _)
      (sum_nonneg fun _ _ => sq_nonneg _) hC
  have hRow (j : ℕ) (hj : j ∈ I) : (∑ x : ZMod q, ‖f j x‖^2) ≤ D^2 := by
    have hD := hm j hj
    have hD0 := (sum_nonneg fun x _ => norm_nonneg _).trans hD
    calc
      _ ≤ ∑ x : ZMod q, D * ‖f j x‖ := by
        refine sum_le_sum fun x hx => ?_
        rw [pow_two]
        exact mul_le_mul_of_nonneg_right
          ((single_le_sum (f := fun y => ‖f j y‖) (fun y _ => norm_nonneg _) hx).trans hD)
          (norm_nonneg _)
      _ ≤ _ := by rw [← mul_sum, pow_two]; exact mul_le_mul_of_nonneg_left hD hD0
  refine (sum_le_sum fun x _ => hCol x).trans ?_
  rw [← mul_sum, sum_comm]
  refine mul_le_mul_of_nonneg_left ((sum_le_sum hRow).trans_eq ?_) hC
  rw [sum_const, nsmul_eq_mul, show I.card = J by simp [I, Nat.card_Icc]]

theorem phase_nat {q : ℕ} [NeZero q] (a r : ℕ) :
    Ex (-(r : ℝ) * ((a : ℝ)/q)) = ZMod.stdAddChar (-(a : ZMod q) * (r : ZMod q)) := by
  have h (z : ℤ) : Ex ((z : ℝ) / q) = ZMod.stdAddChar (z : ZMod q) := by
    rw [ZMod.stdAddChar_coe, Ex]
    congr 1
    push_cast
    ring
  rw [show -(r : ℝ) * ((a : ℝ)/q) = (((-(a:ℤ)) * (r:ℤ) : ℤ) : ℝ) / q by push_cast; ring,
    h]
  push_cast
  rfl

theorem sum_neg_cast {q : ℕ} [NeZero q] (F : ZMod q → ℝ) :
    (∑ a ∈ range q, F (-(a : ZMod q))) = ∑ k : ZMod q, F k := by
  refine sum_bij (fun a _ => -(a : ZMod q)) (fun _ _ => mem_univ _) ?_ ?_ (fun _ _ => rfl)
  · intro a ha b hb h
    exact ((ZMod.natCast_eq_natCast_iff a b q).mp (neg_injective h)).eq_of_lt_of_lt
      (mem_range.mp ha) (mem_range.mp hb)
  · intro k _
    exact ⟨(-k).val, mem_range.mpr (ZMod.val_lt _), by rw [ZMod.natCast_zmod_val, neg_neg]⟩

/- An arbitrary family of coefficients in each j column is allowed.
Only its total variation enters the collision bound. -/
set_option maxHeartbeats 1200000 in
theorem collision_energy {ι : Type*} [DecidableEq ι] {q : ℕ} [NeZero q]
    {n J : ℕ} {D : ℝ} (S : ℕ → Finset ι) (r : ℕ → ι → ℕ) (c : ℕ → ι → ℂ)
    (hr : ∀ j ∈ Icc 1 J, ∀ i ∈ S j, Nat.ModEq q (r j i * j) n)
    (hc : ∀ j ∈ Icc 1 J, (∑ i ∈ S j, ‖c j i‖) ≤ D) :
    (∑ a ∈ numerators q, ‖∑ j ∈ Icc 1 J, ∑ i ∈ S j,
      c j i * Ex (-(r j i : ℝ) * ((a : ℝ)/q))‖^2) ≤
      (q : ℝ) * (((J : ℝ) * (q.gcd n : ℝ) / q + 1) * (J * D^2)) := by
  let f (j : ℕ) (x : ZMod q) := ∑ i ∈ (S j).filter (fun i => (r j i : ZMod q) = x), c j i
  let g (x : ZMod q) := ∑ j ∈ Icc 1 J, f j x
  have hSupp (j : ℕ) (hj : j ∈ Icc 1 J) (x : ZMod q) (hx : f j x ≠ 0) :
      x * j = (n : ZMod q) := by
    by_contra h
    apply hx
    refine sum_eq_zero fun i hi => ?_
    obtain ⟨hiS, hix⟩ := mem_filter.mp hi
    apply False.elim
    apply h
    rw [← hix, ← Nat.cast_mul, ZMod.natCast_eq_natCast_iff]
    exact hr j hj i hiS
  have hMass (j : ℕ) (hj : j ∈ Icc 1 J) : (∑ x, ‖f j x‖) ≤ D := by
    refine le_trans ?_ (hc j hj)
    refine (sum_le_sum fun x _ => norm_sum_le ((S j).filter
      (fun i => (r j i : ZMod q) = x)) (c j)).trans_eq ?_
    exact sum_fiberwise_of_maps_to (g := fun i => (r j i : ZMod q))
      (fun _ _ => mem_univ _) (fun i => ‖c j i‖)
  have hWave (a : ℕ) :
      (∑ j ∈ Icc 1 J, ∑ i ∈ S j, c j i * Ex (-(r j i : ℝ) * ((a : ℝ)/q))) =
        ∑ x : ZMod q, g x * ZMod.stdAddChar (-(a : ZMod q) * x) := by
    simp only [phase_nat, g, sum_mul]
    conv_rhs => rw [sum_comm]
    refine sum_congr rfl fun j _ => ?_
    simp only [f, sum_mul, sum_filter]
    rw [sum_comm (s := (univ : Finset (ZMod q)))]
    simp
  have hSq := fiber_square (n := n) f hSupp hMass
  let F (k : ZMod q) := ‖∑ x : ZMod q, g x * ZMod.stdAddChar (k*x)‖^2
  calc
    _ = ∑ a ∈ numerators q, F (-(a : ZMod q)) :=
      sum_congr rfl fun a _ => by unfold F; rw [hWave a]
    _ ≤ ∑ a ∈ range q, F (-(a : ZMod q)) :=
      sum_le_sum_of_subset_of_nonneg (filter_subset _ _) fun _ _ _ => sq_nonneg _
    _ = ∑ k : ZMod q, F k := sum_neg_cast F
    _ = (q : ℝ) * ∑ x : ZMod q, ‖g x‖^2 :=
      B13BoundedStepProductSavingProof.cyclic_weighted_parseval g
    _ ≤ _ := mul_le_mul_of_nonneg_left hSq (Nat.cast_nonneg _)

end GoldbachB13Mid.Low
end

#print axioms GoldbachB13Mid.Low.collision_energy
