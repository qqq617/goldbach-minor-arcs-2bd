import BridgeExact
import BridgeSpacing

/-! The centred right polynomial on the original closed major arcs. -/
open Finset MeasureTheory Filter
open scoped Classical
open GoldbachB13Mid GoldbachCollab.Moments.A19
open B13BilateralVaughanReductionProof
open DyadicMixedB4Scale DyadicMixedB4PairIntegral DyadicMixedB4EnergyTail
open DyadicMixedB4ArcCenters DyadicMixedB4Fourier DyadicMixedB4ArcDecomposition
open DyadicMixedB4YoungIntegral

noncomputable section
namespace GoldbachCollab.MajorBridge

def rows (n : ℕ) := middlePrimes n ×ˢ Icc 1 (U n)
def cap (n : ℕ) := floorPow n (1/2)
def height (n : ℕ) := cap n * U n

theorem smallU {n : ℕ} (hn : 1 < n) : 1 ≤ U n ∧ U n ≤ cutoffB n ∧ cutoffB n ≤ cap n ∧ cap n ≤ n := by
  refine ⟨(cutoffs hn.le).1, floorPow_mono hn.le (by norm_num : (1:ℝ)/16 ≤ 1/3),
    floorPow_mono hn.le (by norm_num : (1:ℝ)/3 ≤ 1/2), ?_⟩
  exact (floorPow_mono hn.le (by norm_num : (1:ℝ)/2 ≤ 1)).trans
    (by simp [floorPow])

theorem height_bound {n : ℕ} (hn : 1 < n) :
    cutoffB n ≤ height n ∧ (height n : ℝ) ≤ (n : ℝ)^(9/16 : ℝ) ∧ height n ≤ n := by
  obtain ⟨h1,_,hc,_⟩ := smallU hn
  have h : (height n : ℝ) ≤ (n : ℝ)^(9/16 : ℝ) := by
    unfold height cap floorPow U powerFloor
    rw [Nat.cast_mul, show (9:ℝ)/16 = 1/2+1/16 by norm_num,
      Real.rpow_add (by exact_mod_cast (show 0<n by omega) : (0:ℝ) < n)]
    exact mul_le_mul (Nat.floor_le (by positivity)) (Nat.floor_le (by positivity))
      (by positivity) (by positivity)
  refine ⟨hc.trans (Nat.le_mul_of_pos_right _ h1),h,?_⟩
  exact_mod_cast h.trans ((Real.rpow_le_rpow_of_exponent_le
    (by exact_mod_cast hn.le : (1:ℝ) ≤ n) (by norm_num : (9:ℝ)/16 ≤ 1)).trans_eq (Real.rpow_one _))

theorem row_bounds {n : ℕ} (hn : 1 < n) {p : ℕ × ℕ} (hp : p ∈ rows n) :
    p.1.Prime ∧ cutoffB n < p.1 ∧ p.1 ≤ cap n ∧ 1 ≤ p.2 ∧ p.2 ≤ U n := by
  obtain ⟨hb,hd⟩ := mem_product.mp hp
  obtain ⟨h1,h2,h3,_⟩ := mem_middlePrimes.mp hb
  exact ⟨h3,(floorPow_mono hn.le (by norm_num : (1:ℝ)/3 ≤ 111/256)).trans_lt h1,
    h2,mem_Icc.mp hd⟩

theorem prod_inj {n : ℕ} (hn : 1 < n) :
    Set.InjOn (fun p : ℕ × ℕ => p.1*p.2) (↑(rows n) : Set (ℕ × ℕ)) := by
  intro p hp k hk he
  obtain ⟨hpr, hpp, _, _, _⟩ := row_bounds hn hp
  obtain ⟨hkr, _, _, hkp, hku⟩ := row_bounds hn hk
  change p.1 * p.2 = k.1 * k.2 at he
  have hd : p.1 ∣ k.1*k.2 := by rw [← he]; exact dvd_mul_right _ _
  have hb : p.1 = k.1 := by
    rcases hpr.dvd_mul.mp hd with h|h
    · exact (Nat.prime_dvd_prime_iff_eq hpr hkr).mp h
    · exact False.elim ((not_le.mpr hpp) ((Nat.le_of_dvd hkp h).trans (hku.trans (smallU hn).2.1)))
  change p.1 * p.2 = k.1 * k.2 at he
  rw [← hb] at he
  exact Prod.ext hb (Nat.eq_of_mul_eq_mul_left hpr.pos he)

theorem R_steps (n : ℕ) (x : ℝ) :
    R n x = ∑ d ∈ Icc 1 (U n), (muReal d : ℂ) * D n d x := by
  unfold R windowWave pref
  simp only [Finset.sum_filter, Complex.ofReal_sum, Finset.sum_mul, apply_ite Complex.ofReal,
    Complex.ofReal_zero, ite_mul, zero_mul]
  rw [Finset.sum_comm]
  refine sum_congr rfl fun d hd => ?_
  rw [D_eq (mem_Icc.mp hd).1, windowProgression, Finset.mul_sum, Finset.sum_filter]

theorem centred_steps {n : ℕ} (hn : 1 < n) (x : ℝ) :
    Bwave n x + H n * R n x =
    ∑ p ∈ rows n, rightCoefficient p.1 p.2 * (D n (p.1*p.2) x - (p.1 : ℂ)⁻¹ * D n p.2 x) := by
  rw [Bwave, receiptRightWeight_eq, windowWave_middle_eq hn, progressionWave, H, R_steps,
    Finset.sum_mul, ← Finset.sum_add_distrib, rows, Finset.sum_product]
  refine sum_congr rfl fun b hb => ?_
  rw [show floorPow n (1/16) = U n from rfl, Finset.mul_sum, ← Finset.sum_add_distrib]
  refine sum_congr rfl fun d hd => ?_
  rw [D_eq (Nat.mul_pos (mem_middlePrimes.mp hb).2.2.1.pos (mem_Icc.mp hd).1)]
  simp only [rightCoefficient, Complex.ofReal_mul, Complex.ofReal_neg]
  ring

theorem mu_le (d : ℕ) : ‖(muReal d : ℂ)‖ ≤ 1 := by
  rw [Complex.norm_real, Real.norm_eq_abs, muReal]
  exact_mod_cast ArithmeticFunction.abs_moebius_le_one (n := d)

theorem logb_le {n b : ℕ} (hn : 1 < n) (hb : b ∈ middlePrimes n) :
    ‖(ArithmeticFunction.vonMangoldt b : ℂ)‖ ≤ logBudget n := by
  have hp := (mem_middlePrimes.mp hb).2.2.1.pos
  have hle := (mem_middlePrimes.mp hb).2.1.trans (smallU hn).2.2.2
  rw [Complex.norm_real, Real.norm_eq_abs, abs_of_nonneg ArithmeticFunction.vonMangoldt_nonneg]
  exact ArithmeticFunction.vonMangoldt_le_log.trans (DyadicMixedB4TailScale.log_le_logBudget hp hle)

theorem prime_recip_le {n : ℕ} (hn : 1 < n) : (∑ b ∈ middlePrimes n, logBudget n * (b : ℝ)⁻¹) ≤ logBudget n ^ 2 := by
  have hnon := zero_le_one.trans (one_le_logBudget n)
  have hsub : middlePrimes n ⊆ Icc 1 n := by
    intro b hb
    exact mem_Icc.mpr ⟨(mem_middlePrimes.mp hb).2.2.1.pos,
      (mem_middlePrimes.mp hb).2.1.trans (smallU hn).2.2.2⟩
  calc
    _ ≤ ∑ b ∈ Icc 1 n, logBudget n * (b : ℝ)⁻¹ :=
      sum_le_sum_of_subset_of_nonneg hsub fun _ _ _ => by positivity
    _ ≤ _ := by
      rw [← mul_sum, sq]
      apply mul_le_mul_of_nonneg_left _ hnon
      exact (sum_inv_Icc_le n).trans (by
        unfold logBudget
        exact add_le_add le_rfl (Real.log_le_log (by exact_mod_cast (show 0<n by omega)) (by linarith)))

theorem H_bound {n : ℕ} (hn : 1 < n) : ‖H n‖ ≤ logBudget n ^ 2 := by
  calc
    _ ≤ ∑ b ∈ middlePrimes n, ‖(ArithmeticFunction.vonMangoldt b : ℂ) * (b : ℂ)⁻¹‖ := norm_sum_le _ _
    _ ≤ ∑ b ∈ middlePrimes n, logBudget n * (b : ℝ)⁻¹ := by
      refine sum_le_sum fun b hb => ?_
      rw [norm_mul,norm_inv,Complex.norm_natCast]
      exact mul_le_mul_of_nonneg_right (logb_le hn hb) (by positivity)
    _ ≤ _ := prime_recip_le hn

theorem D_near {n q a u : ℕ} {x : ℝ} (hu : 0 < u) (hq : 1 ≤ q) (hd : q ∣ u)
    (hβ : (u : ℝ) * |x - (a : ℝ)/q| ≤ 1/2) :
    ‖D n u x - (u : ℂ)⁻¹ * DyadicMixedB4Geometric.wave 1 (lo n) (hi n) (x-a/q)‖ ≤ 20 := by
  by_cases ho : lo n ≤ hi n
  · have hh : D n u x = D n u (x-a/q) := by
      simpa [D] using wave_at_cell_center hq hd (lo n/u) (hi n/u) a (x-a/q)
    rw [hh]
    exact (norm_scaled_common_window_wave_error hu ho hβ).trans (by linarith [Real.pi_lt_four])
  · have ho' : hi n / u ≤ lo n / u := Nat.div_le_div_right (le_of_not_ge ho)
    simp [D, DyadicMixedB4Geometric.wave, Ioc_eq_empty_of_le ho',
      Ioc_eq_empty_of_le (le_of_not_ge ho)]

theorem row_error {n b d q a : ℕ} {x : ℝ} (hb : b.Prime) (hd : 1 ≤ d)
    (hq : 1 ≤ q) (ha : a.Coprime q) (hqb : q < b) (hx : x ∈ Set.Icc (0 : ℝ) 1)
    (hβ : ((b*d : ℕ) : ℝ) * |x - (a : ℝ)/q| ≤ 1/(2*q)) :
    ‖D n (b*d) x - (b : ℂ)⁻¹ * D n d x‖ ≤
       40 + (if q ∣ b*d then 0 else ‖D n (b*d) x‖) := by
  have hp := hb.pos
  have hb1 : (1 : ℝ) ≤ b := by exact_mod_cast hp
  have hq1 : (1 : ℝ) ≤ q := by exact_mod_cast hq
  have hb' : (d : ℝ) * |x - (a : ℝ)/q| ≤ 1/(2*q) :=
    (mul_le_mul_of_nonneg_right (Nat.cast_le.mpr (Nat.le_mul_of_pos_left d hp)) (abs_nonneg _)).trans hβ
  by_cases h : q ∣ b*d
  · have hqd : q ∣ d := (hb.coprime_iff_not_dvd.mpr
        (Nat.not_dvd_of_pos_of_lt hq hqb)).symm.dvd_of_dvd_mul_left h
    have hs : (1 : ℝ)/(2*q) ≤ 1/2 := by gcongr; linarith
    have hbig := D_near (n := n) (Nat.mul_pos hp hd) hq h (hβ.trans hs)
    have hlit := D_near (n := n) hd hq hqd (hb'.trans hs)
    let z := DyadicMixedB4Geometric.wave 1 (lo n) (hi n) (x-a/q)
    rw [ite_eq_left h, add_zero]
    have hx' : ‖(b : ℂ)⁻¹ * ((d : ℂ)⁻¹ * z - D n d x)‖ ≤ 1 * 20 := by
      rw [norm_mul,norm_inv,Complex.norm_natCast,norm_sub_rev]
      exact mul_le_mul (inv_le_one_of_one_le₀ hb1) hlit (norm_nonneg _) zero_le_one
    rw [show D n (b*d) x - (b : ℂ)⁻¹ * D n d x =
        (D n (b*d) x - ((b*d : ℕ) : ℂ)⁻¹ * z) + (b : ℂ)⁻¹ * ((d : ℂ)⁻¹ * z - D n d x)
        by push_cast; rw [mul_inv]; ring]
    exact (norm_add_le _ _).trans ((add_le_add hbig hx').trans (by norm_num))
  · have hqd : ¬q ∣ d := fun he => h (dvd_mul_of_dvd_right he b)
    obtain ⟨i,_,hi'⟩ := DyadicMixedB4Geometric.nearestCenter d x hx.1 hx.2
    have hpos := det_pos (i := i) ha hqd
    have hdet := D_det_le (n := n) hd hq hb' hi' hpos
    have ht : ‖D n d x‖ ≤ 4 * (b : ℝ) := hdet.trans (by
      calc
        _ ≤ 4 * (q : ℝ) * 1 := mul_le_mul_of_nonneg_left
          (inv_le_one_of_one_le₀ (by exact_mod_cast hpos)) (by positivity)
        _ ≤ _ := by linarith [show (q : ℝ) < b by exact_mod_cast hqb])
    rw [ite_eq_right h]
    apply (norm_sub_le ..).trans
    rw [norm_mul,norm_inv,Complex.norm_natCast]
    have hh := mul_le_mul_of_nonneg_left ht (by positivity : (0 : ℝ) ≤ (b:ℝ)⁻¹)
    rw [show (b : ℝ)⁻¹ * (4*b) = 4 by field_simp] at hh
    linarith

#print axioms row_error

theorem coefficient_le {n : ℕ} (hn : 1 < n) {p : ℕ × ℕ} (hp : p ∈ rows n) :
    ‖rightCoefficient p.1 p.2‖ ≤ logBudget n := by
  simp only [rightCoefficient,Complex.ofReal_mul,Complex.ofReal_neg,norm_mul,norm_neg]
  exact (mul_le_of_le_one_right (norm_nonneg _) (mu_le p.2)).trans
    (logb_le hn (mem_product.mp hp).1)

theorem major_abs_point {n : ℕ} (hn : 1 < n)
    (hw : 2 * height n * cutoffH n ≤ n)
    {x : ℝ} (hx : x ∈ Set.Icc (0:ℝ) 1) (hm : x ∈ wideArcs n) :
    (∑ p ∈ rows n, logBudget n * ‖D n (p.1*p.2) x - (p.1 : ℂ)⁻¹ * D n p.2 x‖) ≤ 56 * height n * logBudget n ^ 2 := by
  obtain ⟨q,a,hq,hQ,_,ha,hm⟩ := hm
  have hq' : (0:ℝ) < q := by exact_mod_cast (show 0 < q from hq)
  have hn' : (0:ℝ) < n := by exact_mod_cast (show 0 < n by omega)
  have hL := one_le_logBudget n
  have h0 := zero_le_one.trans hL
  have hM : q ≤ height n := hQ.trans (height_bound hn).1
  have hβ : (height n : ℝ) * |x - (a : ℝ)/q| ≤ 1/(2*q) := by
    apply (mul_le_mul_of_nonneg_left hm (Nat.cast_nonneg (height n))).trans
    change (height n : ℝ) * ((cutoffH n : ℝ) / (q * (n : ℝ))) ≤ _
    field_simp
    rw [mul_comm _ (2:ℝ), ← mul_assoc]
    exact_mod_cast hw
  have prod_le (p : ℕ × ℕ) (hp : p ∈ rows n) : p.1*p.2 ≤ height n := by
    obtain ⟨_,_,h1,_,h2⟩ := row_bounds hn hp
    exact Nat.mul_le_mul h1 h2
  let v (u : ℕ) := if q ∣ u then (0:ℝ) else ‖D n u x‖
  have vs : (∑ p ∈ rows n, v (p.1*p.2)) ≤ 16 * height n * logBudget n := by
    apply le_trans _ (D_off_sum hq ha hM (height_bound hn).2.2 hx hβ)
    rw [Finset.sum_filter]
    apply Finset.sum_le_sum_of_injOn (fun p : ℕ × ℕ => p.1*p.2) (prod_inj hn)
    · intro u hu
      obtain ⟨p,hp,rfl⟩ := mem_image.mp hu
      obtain ⟨hpr,_,_,hd,_⟩ := row_bounds hn hp
      exact mem_Icc.mpr ⟨Nat.mul_pos hpr.pos hd,prod_le p hp⟩
    · intro p _
      simp [v]
    · intro _ _ _
      split <;> positivity
  have cr : (rows n).card ≤ height n := by
    have h := card_le_card (show middlePrimes n ⊆ Icc 1 (cap n) by
      intro b hb
      exact mem_Icc.mpr ⟨(mem_middlePrimes.mp hb).2.2.1.pos, (mem_middlePrimes.mp hb).2.1⟩)
    simpa [rows,height] using Nat.mul_le_mul_right (U n) h
  calc
    _ ≤ ∑ p ∈ rows n, logBudget n * (40 + v (p.1*p.2)) := by
      refine sum_le_sum fun p hp => ?_
      obtain ⟨hb,hbq,_,hd,_⟩ := row_bounds hn hp
      exact mul_le_mul le_rfl (row_error hb hd hq ha (hQ.trans_lt hbq) hx
        ((mul_le_mul_of_nonneg_right (Nat.cast_le.mpr (prod_le p hp)) (abs_nonneg _)).trans hβ))
        (norm_nonneg _) h0
    _ ≤ _ := by
      rw [← mul_sum, sum_add_distrib, sum_const, nsmul_eq_mul]
      have hc : ((rows n).card : ℝ) ≤ height n := by exact_mod_cast cr
      have ht : ((rows n).card : ℝ) ≤ height n * logBudget n :=
        hc.trans (le_mul_of_one_le_right (by positivity) hL)
      calc
        _ ≤ logBudget n * (56 * height n * logBudget n) :=
          mul_le_mul_of_nonneg_left (by linarith only [ht, vs]) h0
        _ = _ := by ring

theorem major_point {n : ℕ} (hn : 1 < n)
    (hw : 2 * height n * cutoffH n ≤ n)
    {x : ℝ} (hx : x ∈ Set.Icc (0:ℝ) 1) (hm : x ∈ wideArcs n) :
    ‖Bwave n x + H n * R n x‖ ≤ 56 * height n * logBudget n ^ 2 := by
  rw [centred_steps hn]
  apply (norm_sum_le ..).trans
  apply le_trans _ (major_abs_point hn hw hx hm)
  refine sum_le_sum fun p hp => ?_
  rw [norm_mul]
  exact mul_le_mul_of_nonneg_right (coefficient_le hn hp) (norm_nonneg _)

#print axioms major_point
end GoldbachCollab.MajorBridge
end
