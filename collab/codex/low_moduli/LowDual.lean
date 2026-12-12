import LowWindows

/-! A reciprocal-denominator form of the additive large sieve. -/

noncomputable section
open Finset
open scoped Classical
namespace GoldbachB13Mid.Low

/-- Duplicate the q-th term floor(V/q) times. This avoids dyadic boundary losses. -/
theorem repeats {B V : ℕ} (hB : 0 < B) (hV : 0 < V)
    (F : ℕ → ℝ) (hF : ∀ q, 0 ≤ F q) :
    (∑ q ∈ Icc 1 V, if B ≤ q then F q / (q : ℝ) else 0) ≤
      (2 / (V : ℝ)) * ∑ r ∈ Icc 1 (V/B), ∑ q ∈ Icc 1 (V/r), F q := by
  have hv : (0 : ℝ) < V := by exact_mod_cast hV
  have hS (r : ℕ) (hr : r ∈ Icc 1 (V/B)) :
      (∑ q ∈ Icc 1 (V/r), F q) = ∑ q ∈ Icc 1 V, if r ≤ V/q then F q else 0 := by
    rw [← sum_filter]
    refine sum_congr ?_ (fun _ _ => rfl)
    ext q
    simp only [mem_filter, mem_Icc]
    constructor
    · rintro ⟨hq, hqr⟩
      refine ⟨⟨hq, hqr.trans (Nat.div_le_self ..)⟩, (Nat.le_div_iff_mul_le hq).mpr ?_⟩
      rw [Nat.mul_comm]
      exact (Nat.le_div_iff_mul_le (mem_Icc.mp hr).1).mp hqr
    · rintro ⟨⟨hq, _⟩, hrq⟩
      refine ⟨hq, (Nat.le_div_iff_mul_le (mem_Icc.mp hr).1).mpr ?_⟩
      rw [Nat.mul_comm]
      exact (Nat.le_div_iff_mul_le hq).mp hrq
  rw [sum_congr rfl hS, sum_comm, mul_sum]
  refine sum_le_sum fun q hq => ?_
  obtain ⟨hq₀, hqV⟩ := mem_Icc.mp hq
  have hqr : (0 : ℝ) < q := by exact_mod_cast hq₀
  by_cases h : B ≤ q
  · have hSub := (show V/q ≤ V/B from Nat.div_le_div_left h hB)
    have hI : (Icc 1 (V/B)).filter (fun r => r ≤ V/q) = Icc 1 (V/q) := by
      ext r
      simp only [mem_filter, mem_Icc]
      omega
    have hEst : (V : ℝ) ≤ 2 * (V/q : ℕ) * (q : ℝ) := by
      have hq' : 1 ≤ V/q := Nat.div_pos hqV hq₀
      have hlt : V < (V/q + 1) * q :=
        (Nat.div_lt_iff_lt_mul hq₀).mp (Nat.lt_succ_self _)
      exact_mod_cast hlt.le.trans (Nat.mul_le_mul_right q (by omega : V/q + 1 ≤ 2*(V/q)))
    rw [ite_eq_left h, ← sum_filter, hI, sum_const, Nat.card_Icc, Nat.add_sub_cancel, nsmul_eq_mul]
    calc
      _ = F q * (1/(q : ℝ)) := by ring
      _ ≤ F q * (2 * (V/q : ℕ) / (V : ℝ)) :=
        mul_le_mul_of_nonneg_left ((div_le_div_iff₀ hqr hv).mpr (by simpa using hEst)) (hF q)
      _ = _ := by ring
  · rw [ite_eq_right h]
    exact mul_nonneg (by positivity) (sum_nonneg fun r _ => by split <;> [exact hF _; exact le_rfl])

theorem reciprocal_sieve {R B V : ℕ} (hB : 0 < B) (hV : 0 < V) (hR : R ≤ B*V)
    {L Z : ℝ} (hL : 1 ≤ L) (hZ : 0 ≤ Z)
    (hSum : (∑ r ∈ Icc 1 V, (r : ℝ)⁻¹) ≤ L)
    (F : ℕ → ℝ) (hF : ∀ q, 0 ≤ F q)
    (hLS : ∀ Q, (∑ q ∈ Icc 1 Q, F q) ≤ (Real.pi * (R : ℝ) + (Q : ℝ)^2) * Z) :
    (∑ q ∈ Icc 1 V, if B ≤ q then F q / (q : ℝ) else 0) ≤ 10 * V * L * Z := by
  have hv : (0 : ℝ) < V := by exact_mod_cast hV
  have hL0 := zero_le_one.trans hL
  let I := Icc 1 (V/B)
  have hH : (∑ r ∈ I, (r : ℝ)⁻¹) ≤ L :=
    (sum_le_sum_of_subset_of_nonneg (Icc_subset_Icc_right (Nat.div_le_self V B))
      (fun _ _ _ => by positivity)).trans hSum
  have hRR : ((V/B : ℕ) : ℝ) * (R : ℝ) ≤ (V : ℝ)^2 := by
    rw [pow_two]
    exact_mod_cast ((Nat.mul_le_mul_left (V/B) hR).trans (by
      rw [← Nat.mul_assoc]
      exact Nat.mul_le_mul_right _ (Nat.div_mul_le_self V B)))
  have hSquare (r : ℕ) (hr : r ∈ I) :
      ((V/r : ℕ) : ℝ)^2 ≤ (V : ℝ)^2 * (r : ℝ)⁻¹ := by
    have hr0 : 0 < r := (mem_Icc.mp hr).1
    have hrr : (0 : ℝ) < r := by exact_mod_cast hr0
    have h₁ : ((V/r : ℕ) : ℝ) ≤ V := by exact_mod_cast Nat.div_le_self V r
    have h₂ : ((V/r : ℕ) : ℝ) * r ≤ V := by exact_mod_cast Nat.div_mul_le_self V r
    rw [← div_eq_mul_inv, le_div_iff₀ hrr, pow_two, mul_assoc, pow_two]
    exact mul_le_mul h₁ h₂ (by positivity) (by positivity)
  have hTot : (∑ r ∈ I, (Real.pi * (R : ℝ) + ((V/r : ℕ) : ℝ)^2)) ≤ 5 * (V : ℝ)^2 * L := by
    rw [sum_add_distrib, sum_const, nsmul_eq_mul]
    have hI : I.card = V/B := by simp [I, Nat.card_Icc]
    rw [hI]
    have h₁ : ((V/B : ℕ) : ℝ) * (Real.pi * (R : ℝ)) ≤ 4 * (V : ℝ)^2 := by
      rw [mul_left_comm]
      exact mul_le_mul Real.pi_le_four hRR (by positivity) (by norm_num)
    have h₂ : (∑ r ∈ I, ((V/r : ℕ) : ℝ)^2) ≤ (V : ℝ)^2 * L := by
      refine (sum_le_sum hSquare).trans ?_
      rw [← mul_sum]
      exact mul_le_mul_of_nonneg_left hH (sq_nonneg _)
    linarith only [h₁, h₂, mul_le_mul_of_nonneg_left hL (sq_nonneg (V : ℝ))]
  refine (repeats hB hV F hF).trans ?_
  calc
    _ ≤ (2 / (V : ℝ)) * ∑ r ∈ I, (Real.pi * (R : ℝ) + ((V/r : ℕ) : ℝ)^2) * Z :=
      mul_le_mul_of_nonneg_left (sum_le_sum fun _ _ => hLS _) (by positivity)
    _ ≤ (2 / (V : ℝ)) * (5 * (V : ℝ)^2 * L * Z) := by
      rw [← sum_mul]
      exact mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_right hTot hZ) (by positivity)
    _ = _ := by field_simp; ring

abbrev Mode := (Σ _ : ℕ, ℕ)

def numerators (q : ℕ) : Finset ℕ := (range q).filter (fun a => a.Coprime q)

def dualValue (M R : ℕ) (z : ℕ → ℂ) (t : Mode) : ℂ :=
  ∑ w ∈ Ico M (M+R), z w * reducedFractionExponential t w

theorem dual_bound (M : ℕ) {R B V : ℕ} (hB : 0 < B) (hV : 0 < V) (hR : R ≤ B*V)
    {L : ℝ} (hL : 1 ≤ L) (hSum : (∑ r ∈ Icc 1 V, (r : ℝ)⁻¹) ≤ L) (z : ℕ → ℂ) :
    (∑ t ∈ reducedFractionModes V,
      if B ≤ t.1 then ‖dualValue M R z t‖^2 / (t.1 : ℝ) else 0) ≤
        10 * V * L * ∑ w ∈ Ico M (M+R), ‖z w‖^2 := by
  let F (q : ℕ) := ∑ a ∈ numerators q, ‖dualValue M R z ⟨q,a⟩‖^2
  have hF (q : ℕ) : 0 ≤ F q := sum_nonneg fun _ _ => sq_nonneg _
  have hLS (Q : ℕ) : (∑ q ∈ Icc 1 Q, F q) ≤
      (Real.pi * (R : ℝ) + (Q : ℝ)^2) * ∑ w ∈ Ico M (M+R), ‖z w‖^2 :=
    Conjectures.Goldbach.AnalyticLargeSieve M R Q z
  refine le_trans ?_ (reciprocal_sieve hB hV hR hL (sum_nonneg fun _ _ => sq_nonneg _) hSum F hF hLS)
  unfold reducedFractionModes
  rw [sum_sigma]
  refine le_of_eq (sum_congr rfl fun q _ => ?_)
  by_cases h : B ≤ q
  · simp only [h, ↓reduceIte, F, numerators, sum_div]
  · simp [h]


theorem weighted_sieve (M : ℕ) {R B V : ℕ} (hB : 0 < B) (hV : 0 < V) (hR : R ≤ B*V)
    {L : ℝ} (hL : 1 ≤ L) (hSum : (∑ r ∈ Icc 1 V, (r : ℝ)⁻¹) ≤ L)
    (z : ℕ → ℂ) (c : Mode → ℂ) (hc : ∀ t ∈ reducedFractionModes V, t.1 < B → c t = 0) :
    ‖∑ w ∈ Ico M (M+R), z w * ∑ t ∈ reducedFractionModes V, c t * reducedFractionExponential t w‖^2 ≤
      (∑ t ∈ reducedFractionModes V, (t.1 : ℝ) * ‖c t‖^2) *
        (10 * V * L * ∑ w ∈ Ico M (M+R), ‖z w‖^2) := by
  let W := Ico M (M+R)
  let S := reducedFractionModes V
  let v := dualValue M R z
  let a (t : Mode) := Real.sqrt t.1 * ‖c t‖
  let b (t : Mode) := if B ≤ t.1 then ‖v t‖ / Real.sqrt t.1 else 0
  have hSwap : (∑ w ∈ W, z w * ∑ t ∈ S, c t * reducedFractionExponential t w) =
      ∑ t ∈ S, c t * v t := by
    simp only [mul_sum, v, dualValue, W]
    rw [sum_comm]
    exact sum_congr rfl fun _ _ => sum_congr rfl fun _ _ => mul_left_comm ..
  have hProd (t : Mode) (ht : t ∈ S) : ‖c t * v t‖ = a t * b t := by
    dsimp only [a, b]
    by_cases h : B ≤ t.1
    · have hP : 0 < t.1 := hB.trans_le h
      have hQ : 0 < Real.sqrt (t.1 : ℝ) := by positivity
      rw [ite_eq_left h, norm_mul]
      field_simp
    · simp [h, hc t ht (lt_of_not_ge h)]
  have ha : (∑ t ∈ S, (a t)^2) = ∑ t ∈ S, (t.1 : ℝ) * ‖c t‖^2 := by
    exact sum_congr rfl fun t _ => by unfold a; rw [mul_pow, Real.sq_sqrt (Nat.cast_nonneg _)]
  have hb : (∑ t ∈ S, (b t)^2) ≤ 10 * V * L * ∑ w ∈ W, ‖z w‖^2 := by
    refine le_trans (le_of_eq (sum_congr rfl fun t _ => ?_)) (dual_bound M hB hV hR hL hSum z)
    dsimp only [b, v]
    split <;> simp [div_pow, Real.sq_sqrt (Nat.cast_nonneg _)]
  rw [hSwap]
  have hTri := (norm_sum_le S (fun t => c t * v t)).trans_eq (sum_congr rfl hProd)
  refine (pow_le_pow_left₀ (norm_nonneg _) hTri 2).trans ((sum_mul_sq_le_sq_mul_sq S a b).trans ?_)
  rw [ha]
  exact mul_le_mul_of_nonneg_left hb (sum_nonneg fun t _ => by positivity)

end GoldbachB13Mid.Low
end

#print axioms GoldbachB13Mid.Low.weighted_sieve
