import CentreGood

/-! The weighted Cauchy step uses the original sharp windows, with no dyadic partition. -/
open Finset Filter
open scoped Classical
open GoldbachCollab.Moments.A19
noncomputable section
namespace GoldbachCollab.MajorBridge

def val (n v : ℕ) : ℝ := ∑ a ∈ slice n v, P n a * P n (n-a*v)
def bilinear (n : ℕ) : ℝ := ∑ v ∈ Icc 1 n, ArithmeticFunction.vonMangoldt v * val n v
def secondMoment (n : ℕ) : ℝ := ∑ v ∈ Icc 1 n, (v:ℝ)*(val n v)^2

theorem bilinear_eq (n : ℕ) :
    (bilinear n : ℂ) =
      ∑ m ∈ Ioo (edge n) (n-edge n), (∑ a ∈ left n m, original n m a) * muPrefix n (n-m) := by
  unfold bilinear val
  simp only [Finset.mul_sum]
  rw [product_sum n (fun a v => ArithmeticFunction.vonMangoldt v * (P n a * P n (n-a*v))),
    Complex.ofReal_sum]
  refine sum_congr rfl fun m _ => ?_
  rw [Complex.ofReal_sum, sum_mul]
  refine sum_congr rfl fun a ha => ?_
  have hd := Nat.dvd_of_mem_divisors (mem_filter.mp ha).1
  rw [Nat.mul_div_cancel' hd,Complex.ofReal_mul,Complex.ofReal_mul,prefix_cast,prefix_cast,original]
  ring

theorem cauchy_moment {n : ℕ} (hn : 1 ≤ n) : (bilinear n)^2 ≤ L n ^ 3 * secondMoment n := by
  let f := fun v : ℕ => ArithmeticFunction.vonMangoldt v / Real.sqrt (v:ℝ)
  let g := fun v : ℕ => Real.sqrt (v:ℝ) * val n v
  have hl := zero_le_one.trans (one_L n)
  have hf : (∑ v ∈ Icc 1 n, f v ^ 2) ≤ L n ^ 3 := by
    calc
      _ ≤ ∑ v ∈ Icc 1 n, L n ^ 2 * (v:ℝ)⁻¹ := by
        refine sum_le_sum fun v hv => ?_
        have hp : (0:ℝ) < v := by exact_mod_cast (mem_Icc.mp hv).1
        have hb : ArithmeticFunction.vonMangoldt v ≤ L n := by
          apply ArithmeticFunction.vonMangoldt_le_log.trans
          exact (Real.log_le_log hp (show (v:ℝ) ≤ (n:ℝ)+2 by
            linarith [show (v:ℝ) ≤ n by exact_mod_cast (mem_Icc.mp hv).2])).trans
              (by unfold L; linarith)
        unfold f
        rw [div_pow, Real.sq_sqrt hp.le, div_eq_mul_inv]
        exact mul_le_mul_of_nonneg_right (pow_le_pow_left₀ ArithmeticFunction.vonMangoldt_nonneg hb _)
          (by positivity)
      _ ≤ _ := by
        rw [← mul_sum,show L n ^ 3 = L n ^ 2 * L n by ring]
        exact mul_le_mul_of_nonneg_left (harmonic_le_L hn le_rfl) (sq_nonneg _)
  have he : bilinear n = ∑ v ∈ Icc 1 n, f v * g v := by
    refine sum_congr rfl fun v hv => ?_
    have hp : 0 < v := (mem_Icc.mp hv).1
    unfold f g
    rw [← mul_assoc,div_mul_cancel₀ _ (by positivity)]
  have hg : secondMoment n = ∑ v ∈ Icc 1 n, g v ^ 2 := by
    refine sum_congr rfl fun v _ => ?_
    unfold g
    rw [mul_pow,Real.sq_sqrt (Nat.cast_nonneg _)]
  rw [he,hg]
  exact (sum_mul_sq_le_sq_mul_sq _ f g).trans (mul_le_mul_of_nonneg_right hf
    (sum_nonneg fun _ _ => sq_nonneg _))

theorem expand_moment (n : ℕ) :
    secondMoment n = mass n (fun v a b =>
      P n a * P n b * (P n (n-a*v) * P n (n-b*v))) := by
  unfold secondMoment val mass
  refine sum_congr rfl fun v _ => congrArg ((v:ℝ) * ·) ?_
  rw [sq,sum_mul_sum]
  refine sum_congr rfl fun b _ => sum_congr rfl fun a _ => ?_
  ring

#print axioms bilinear_eq
#print axioms cauchy_moment

end GoldbachCollab.MajorBridge
end
