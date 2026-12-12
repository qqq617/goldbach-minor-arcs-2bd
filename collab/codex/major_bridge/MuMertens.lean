import MuHyperbola
import MuSmooth

/-! Transfer ordinary cancellation to a reciprocal weight by finite sums only. -/
open Finset Filter
open scoped Classical
open GoldbachCollab.Moments.A19
noncomputable section
namespace GoldbachCollab.MajorBridge

theorem floor_gap (T d : ℕ) (hd : 1 ≤ d) :
    |(T:ℝ)/d - ((T/d:ℕ):ℝ)| ≤ 1 := by
  have hd0 : (0:ℝ) < d := by exact_mod_cast hd
  have hb : ((T/d:ℕ):ℝ)*d ≤ T := by exact_mod_cast Nat.div_mul_le_self T d
  have h : T ≤ (1+T/d)*d := by
    have ht := Nat.mod_add_div T d
    have hm := Nat.mod_lt T hd
    rw [Nat.add_mul,Nat.one_mul,Nat.mul_comm (T/d)]
    omega
  rw [abs_of_nonneg (sub_nonneg.mpr ((le_div_iff₀ hd0).mpr hb)),sub_le_iff_le_add,div_le_iff₀ hd0]
  exact_mod_cast h

theorem floorMu_close (x : ℕ) : |(x:ℝ)^2 * plainMu x - floorMu x| ≤ x := by
  rw [plainMu,floorMu,mul_sum,←sum_sub_distrib]
  apply (abs_sum_le_sum_abs ..).trans
  calc
    _ ≤ ∑ _ ∈ Icc 1 x, (1:ℝ) := by
      refine sum_le_sum fun d hd => ?_
      have h := mul_le_mul (mob_le d) (floor_gap (x^2) d (mem_Icc.mp hd).1) (abs_nonneg _) zero_le_one
      rw [← abs_mul,one_mul,Nat.cast_pow] at h
      exact (le_of_eq (congrArg abs (by ring))).trans h
    _ = _ := by simp [Nat.card_Icc]

theorem L_mono : Monotone L := by
  intro i j h
  apply add_le_add le_rfl
  exact Real.log_le_log (by positivity) (add_le_add (Nat.cast_le.mpr h) le_rfl)

theorem L_pow_le (k : ℕ) :
    ∃ J : ℝ, 0 ≤ J ∧ ∀ x : ℕ, 1 ≤ x → L x^k ≤ J*x := by
  refine ⟨2^k * (1 + (k.factorial:ℝ)*3),by positivity,fun x hx => ?_⟩
  have hx1 : (1:ℝ) ≤ x := by exact_mod_cast hx
  have hx3 : (1:ℝ) ≤ (x:ℝ)+2 := by linarith
  apply (powers_sum zero_le_one (Real.log_nonneg hx3) k).trans
  rw [one_pow,mul_assoc,add_mul,one_mul,mul_assoc]
  exact mul_le_mul_of_nonneg_left (add_le_add hx1 ((log_pow_factor hx3 k).trans
    (mul_le_mul_of_nonneg_left (by linarith) (by positivity)))) (by positivity)

theorem tails_bound {k : ℕ} {C : ℝ} (hc : 0 ≤ C)
    (h : ∀ t : ℕ, 1 ≤ t → |mertens t| * L t ^ (k+1) ≤ C * t)
    {x : ℕ} (hx : 1 ≤ x) :
    |∑ k ∈ Icc 1 x, mertens (x^2/k)| * L x ^ k ≤ C * (x:ℝ)^2 := by
  have hl0 := zero_lt_one.trans_le (one_L x)
  apply le_of_mul_le_mul_right _ hl0
  rw [mul_assoc,← pow_succ]
  apply (mul_le_mul_of_nonneg_right (abs_sum_le_sum_abs ..) (pow_pos hl0 _).le).trans
  rw [sum_mul]
  calc
    _ ≤ ∑ k ∈ Icc 1 x, C * (x:ℝ)^2 * (k:ℝ)⁻¹ := by
      refine sum_le_sum fun k hk => ?_
      have hq := quotient_ge hk
      apply (mul_le_mul_of_nonneg_left (pow_le_pow_left₀ hl0.le
        (L_mono hq) _) (abs_nonneg _)).trans
      apply (h _ (hx.trans hq)).trans
      rw [mul_assoc,← div_eq_mul_inv]
      apply mul_le_mul_of_nonneg_left _ hc
      rw [le_div_iff₀ (by exact_mod_cast (mem_Icc.mp hk).1 : (0:ℝ)<k)]
      exact_mod_cast Nat.div_mul_le_self (x^2) k
    _ ≤ _ := by
      rw [←mul_sum]
      exact mul_le_mul_of_nonneg_left (harmonic_le_L hx le_rfl) (by positivity)

set_option maxRecDepth 4096 in
theorem plain_of_mertens_at (k : ℕ)
    (h : ∃ C : ℝ, 0 ≤ C ∧ ∀ t : ℕ, 1 ≤ t → |mertens t| * L t ^ (k+1) ≤ C*t) :
    PlainEstimateAt k := by
  obtain ⟨C,hc,hh⟩ := h
  obtain ⟨J,hj,hp⟩ := L_pow_le k
  refine ⟨2*(J+C),by positivity,fun x hx => ?_⟩
  have hx1 : (1:ℝ) ≤ x := by exact_mod_cast hx
  have hx0 := zero_lt_one.trans_le hx1
  have hl := one_L x
  have hl0 := zero_lt_one.trans_le hl
  have hm : |mertens x| * L x ^ k ≤ C * x :=
    (mul_le_mul_of_nonneg_left (pow_le_pow_right₀ hl (Nat.le_succ k))
      (abs_nonneg _)).trans (hh x hx)
  let S := ∑ k ∈ Icc 1 x, mertens (x^2/k)
  have hi : |(x:ℝ)^2 * plainMu x| ≤ 2*(x:ℝ) + (x:ℝ)*|mertens x| + |S| := by
    have h1 : (x:ℝ)^2 * plainMu x = ((x:ℝ)^2 * plainMu x - floorMu x) +
      ((1 + (x:ℝ) * mertens x) - S) := by
      unfold S
      linarith only [hyperbola hx]
    rw [h1]
    apply (abs_add_le ..).trans
    apply (add_le_add (floorMu_close x) ((abs_sub ..).trans
      (add_le_add (abs_add_le ..) le_rfl))).trans
    rw [abs_one,abs_mul,abs_of_pos hx0]
    linarith
  apply le_of_mul_le_mul_left _ (sq_pos_of_pos hx0)
  rw [←mul_assoc,← abs_of_nonneg (sq_nonneg (x:ℝ))] -- distribute before comparing
  rw [←abs_mul,abs_of_nonneg (sq_nonneg (x:ℝ))]
  have hlp : 0 ≤ L x ^ k := pow_nonneg hl0.le _
  apply (mul_le_mul_of_nonneg_right hi hlp).trans
  rw [add_mul,add_mul,mul_assoc (x:ℝ) |mertens x|]
  apply (add_le_add (add_le_add (mul_le_mul_of_nonneg_left (hp _ hx) (show 0 ≤ 2*(x:ℝ) by positivity))
    (mul_le_mul_of_nonneg_left hm hx0.le)) (tails_bound hc hh hx)).trans
  exact le_of_eq (by ring)

theorem plain_of_mertens (h : MertensBound) : PlainEstimate :=
  plain_of_mertens_at 100 h

#print axioms plain_of_mertens

end GoldbachCollab.MajorBridge
end
