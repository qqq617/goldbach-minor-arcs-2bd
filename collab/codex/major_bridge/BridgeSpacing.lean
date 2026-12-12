import BridgeBase

/-! Near a reduced rational, sum the geometric bounds over distinct products. -/
open Finset GoldbachB13Mid B13BilateralVaughanReductionProof
open DyadicMixedB4Geometric DyadicMixedB4EnergyTail
open scoped Classical
noncomputable section
namespace GoldbachCollab.MajorBridge

def lo (n : ℕ) := floorPow n (63/64)
def hi (n : ℕ) := n - lo n - 1
def D (n u : ℕ) := wave u (lo n / u) (hi n / u)

theorem D_eq {u : ℕ} (hu : 0 < u) (n : ℕ) (t : ℝ) :
    D n u t = windowProgression n u t := by
  have he : Ioc (lo n) (hi n) = trim n := by
    ext j
    simp only [trim, lo, hi, mem_Ioc, mem_Ioo]
    omega
  unfold D wave windowProgression
  refine sum_bij (fun j _ => u * j) ?_ ?_ ?_ ?_
  · intro j hj
    exact mem_filter.mpr ⟨he ▸ (mem_scaled_window_iff hu).mp hj, dvd_mul_right u j⟩
  · exact fun _ _ _ _ h => Nat.eq_of_mul_eq_mul_left hu h
  · intro k hk
    obtain ⟨hk, j, rfl⟩ := mem_filter.mp hk
    exact ⟨j, (mem_scaled_window_iff hu).mpr (he.symm ▸ hk), rfl⟩
  · exact fun _ _ => rfl

theorem D_cont (n u : ℕ) : Continuous (D n u) := by
  unfold D wave DyadicMixedB4Geometric.phase
  fun_prop

def det (q a u i : ℕ) : ℤ := (u : ℤ) * a - (i : ℤ) * q

theorem det_pos {q a u i : ℕ} (ha : a.Coprime q) (hu : ¬ q ∣ u) :
    1 ≤ (det q a u i).natAbs := by
  have h : det q a u i ≠ 0 := by
    intro h
    have hev : u*a = i*q := by exact_mod_cast sub_eq_zero.mp h
    exact hu (ha.symm.dvd_of_dvd_mul_right (hev.symm ▸ dvd_mul_left q i))
  omega

theorem det_inj {q a : ℕ} (ha : a.Coprime q) (i : ℕ → ℕ) :
    Function.Injective (fun u : ℕ =>
      ((decide (0 ≤ det q a u (i u)), (det q a u (i u)).natAbs),u/q)) := by
  intro u v h
  simp only [Prod.mk.injEq, decide_eq_decide] at h
  have he : det q a u (i u) = det q a v (i v) := by omega
  have hm : u ≡ v [MOD q] := by
    apply Nat.ModEq.cancel_right_of_coprime ha.symm
    apply Nat.modEq_iff_dvd.mpr
    refine ⟨(i v : ℤ) - i u, ?_⟩
    unfold det at he
    push_cast
    linarith
  change u % q = v % q at hm
  have heq := Nat.mod_add_div u q
  rw [hm, h.2, Nat.mod_add_div] at heq
  exact heq.symm

theorem det_bounds {u q a i : ℕ} {x : ℝ} (hq : 1 ≤ q)
    (hβ : (u : ℝ) * |x - (a : ℝ)/q| ≤ 1/(2*q))
    (hi' : |(u : ℝ)*x-i| ≤ 1/2) (hpos : 1 ≤ (det q a u i).natAbs) :
    (det q a u i).natAbs ≤ q ∧
    ((det q a u i).natAbs : ℝ) ≤ 2*q*|(u : ℝ)*x-i| := by
  have hq' : (1 : ℝ) ≤ q := by exact_mod_cast hq
  have hqp : (0 : ℝ) < q := by linarith
  have h1 : (1 : ℝ) ≤ (det q a u i).natAbs := by exact_mod_cast hpos
  have h2 : ((det q a u i).natAbs : ℝ) ≤
      (q : ℝ)*|(u : ℝ)*x-i| + 1/2 := by
    rw [show ((det q a u i).natAbs : ℝ) = |((det q a u i : ℤ) : ℝ)| by
      rw [← Int.cast_abs, ← Int.natCast_natAbs, Int.cast_natCast], det]
    push_cast
    rw [show (u : ℝ)*a-i*q = q*(u*x-i) - q*(u*(x-a/q)) by field_simp; ring]
    apply (abs_sub ..).trans
    rw [abs_mul, abs_mul (q : ℝ), abs_of_pos hqp, abs_mul (u : ℝ), abs_of_nonneg (Nat.cast_nonneg u : (0:ℝ) ≤ u)]
    exact add_le_add le_rfl (by
      have := (le_div_iff₀ (by positivity : (0 : ℝ) < 2*q)).mp hβ
      linarith)
  constructor
  · exact_mod_cast (show ((det q a u i).natAbs : ℝ) ≤ q from
      by linarith [mul_le_mul_of_nonneg_left hi' hqp.le])
  · linarith

theorem D_det_le {n q a u i : ℕ} {x : ℝ} (hu : 0 < u) (hq : 1 ≤ q)
    (hβ : (u : ℝ) * |x - (a : ℝ)/q| ≤ 1/(2*q)) (hi' : |(u : ℝ)*x-i| ≤ 1/2)
    (hpos : 1 ≤ (det q a u i).natAbs) :
    ‖D n u x‖ ≤ 4*q*((det q a u i).natAbs : ℝ)⁻¹ := by
  let r := (det q a u i).natAbs
  have hp : (0 : ℝ) < r := by exact_mod_cast (show 0 < r from hpos)
  have hu' : (0 : ℝ) < u := by exact_mod_cast hu
  have hq' : (0 : ℝ) < q := by exact_mod_cast (show 0 < q from hq)
  have hn : hi n / u ≤ n / u := Nat.div_le_div_right (by unfold hi; omega)
  apply (waveBound (l := lo n / u) hu hn hi').trans
  have h := (det_bounds hq hβ hi' hpos).2
  rw [show (u : ℝ)*x-i = u*(x-i/u) by field_simp, abs_mul, abs_of_pos hu'] at h
  unfold smoothKernel
  generalize |x - (i : ℝ) / u| = y at h ⊢
  have hy : 0 ≤ y := by
    by_contra! hneg
    have hh := mul_neg_of_pos_of_neg hu' hneg
    exact hp.not_ge (h.trans (mul_neg_of_pos_of_neg (by positivity) hh).le)
  generalize hr : 1 / ((n : ℝ) + 1) = w
  have hw : 0 < w := hr ▸ by positivity
  have ht : 0 < ((det q a u i).natAbs : ℝ) := hp
  field_simp
  nlinarith [show (0 : ℝ) ≤ 2*q*u*w by positivity]

theorem D_off_sum {n q a M : ℕ} {x : ℝ} (hq : 1 ≤ q) (ha : a.Coprime q)
    (hM : q ≤ M) (hN : M ≤ n) (hx : x ∈ Set.Icc (0 : ℝ) 1)
    (hβ : (M : ℝ) * |x - (a : ℝ)/q| ≤ 1/(2*q)) :
    (∑ u ∈ Icc 1 M with ¬ q ∣ u, ‖D n u x‖) ≤ 16 * M * logBudget n := by
  choose i _ hnear using fun u => nearestCenter u x hx.1 hx.2
  let S := (Icc 1 M).filter (fun u => ¬q ∣ u)
  let code := fun u : ℕ => ((decide (0 ≤ det q a u (i u)), (det q a u (i u)).natAbs), u/q)
  let T := (univ (α := Bool) ×ˢ Icc 1 q) ×ˢ range (M/q+1)
  have small (u : ℕ) (h : u ∈ S) : (u : ℝ) * |x - (a : ℝ)/q| ≤ 1/(2*q) :=
    (mul_le_mul_of_nonneg_right (Nat.cast_le.mpr (mem_Icc.mp (mem_filter.mp h).1).2)
      (abs_nonneg _)).trans hβ
  calc
    _ ≤ ∑ z ∈ T, 4*(q : ℝ)*(z.1.2 : ℝ)⁻¹ := by
      apply Finset.sum_le_sum_of_injOn code (det_inj ha i).injOn
      · intro z hz
        obtain ⟨u, h, rfl⟩ := mem_image.mp hz
        have hp := det_pos (i := i u) ha (mem_filter.mp h).2
        exact mem_product.mpr ⟨mem_product.mpr ⟨mem_univ _,
          mem_Icc.mpr ⟨hp, (det_bounds hq (small u h) (hnear u) hp).1⟩⟩,
          mem_range.mpr (Nat.lt_succ_of_le (Nat.div_le_div_right (mem_Icc.mp (mem_filter.mp h).1).2))⟩
      · intro u h
        exact D_det_le (mem_Icc.mp (mem_filter.mp h).1).1 hq (small u h) (hnear u)
          (det_pos ha (mem_filter.mp h).2)
      · intro _ _ _; positivity
    _ = 8 * (((M / q : ℕ) : ℝ) + 1) * q * (∑ j ∈ Icc 1 q, (j : ℝ)⁻¹) := by
      simp only [T, sum_product, sum_const, card_range, nsmul_eq_mul, ← mul_sum,
        card_univ, Fintype.card_bool]
      push_cast
      ring
    _ ≤ 16 * M * logBudget n := by
      have hdiv : ((M/q : ℕ) : ℝ)*q ≤ M := by exact_mod_cast Nat.div_mul_le_self M q
      have hsum := (sum_inv_Icc_le q).trans (show 1 + Real.log (q : ℝ) ≤ logBudget n by
        unfold logBudget
        exact add_le_add le_rfl (Real.log_le_log (by exact_mod_cast (show 0 < q from hq))
          ((Nat.cast_le.mpr (hM.trans hN)).trans (by linarith))))
      exact mul_le_mul (by linarith [show (q : ℝ) ≤ M by exact_mod_cast hM]) hsum
        (by positivity) (by positivity)

#print axioms D_off_sum
end GoldbachCollab.MajorBridge
end
