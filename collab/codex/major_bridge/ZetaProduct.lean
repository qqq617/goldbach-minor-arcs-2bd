import ZetaMove

/-! The classical 3-4-1 estimate, with the pole removed. -/
open Finset Filter
open scoped Classical Topology
noncomputable section
namespace GoldbachCollab.MajorBridge

def vert (u t : ℝ) : ℂ := 1 + (u:ℂ) + Complex.I * t

theorem vert_re {u : ℝ} (hu : 0 < u) (t : ℝ) : 1 < (vert u t).re := by
  simp [vert,hu]

theorem vert_up {u : ℝ} (hu : 0 ≤ u) (t : ℝ) : ‖vert u t - 1‖ ≤ u + |t| := by
  rw [vert,show (1:ℂ)+u+Complex.I*t-1 = (u:ℂ)+Complex.I*t by ring]
  apply (norm_add_le ..).trans
  rw [Complex.norm_of_nonneg hu,norm_mul,Complex.norm_I,one_mul,Complex.norm_real,Real.norm_eq_abs]

theorem vert_down (u t : ℝ) : |t| ≤ ‖vert u t - 1‖ := by
  simpa [vert] using Complex.abs_im_le_norm (vert u t-1)

theorem norm_zeta_identity {s : ℂ} (hs : 1 < s.re) :
    ‖s-1‖ * ‖riemannZeta s‖ = ‖regularZeta s‖ * ‖s‖ := by
  rw [regularZeta,norm_div,norm_mul,div_mul_cancel₀ _ (norm_ne_zero_iff.mpr (s_ne_zero hs))]

theorem zeta_real_small {u : ℝ} (hu : 0 < u) (hu1 : u ≤ 1) :
    ‖riemannZeta (1+u)‖ ≤ 6/u := by
  have hs : 1 < ((1:ℂ)+u).re := by simpa using hu
  have he : ‖(1:ℂ)+u-1‖ = u := by rw [add_sub_cancel_left,Complex.norm_of_nonneg hu.le]
  have h1 := zApprox_one hs
  rw [he] at h1
  have h2 : ‖regularZeta (1+u)‖ ≤ 3 :=
    (norm_le_norm_sub_add _ 1).trans (by rw [norm_one]; linarith)
  have h3 : ‖(1:ℂ)+u‖ ≤ 2 :=
    (norm_add_le ..).trans (by rw [norm_one,Complex.norm_of_nonneg hu.le]; linarith)
  have hid := norm_zeta_identity hs
  rw [he] at hid
  rw [le_div_iff₀ hu,mul_comm,hid]
  exact (mul_le_mul h2 h3 (norm_nonneg _) (by norm_num)).trans (by norm_num)

theorem zeta_far {u t : ℝ} (hu : 0 < u) (ht : 1/16 ≤ |t|) :
    ‖riemannZeta (vert u t)‖ ≤ 17 * ‖regularZeta (vert u t)‖ := by
  let s := vert u t
  have h0 : (1:ℝ)/16 ≤ ‖s-1‖ := ht.trans (vert_down ..)
  have h1 : ‖s‖ ≤ 17*‖s-1‖ :=
    (norm_le_norm_sub_add s 1).trans (by rw [norm_one]; linarith)
  apply le_of_mul_le_mul_left _ (show 0 < ‖s-1‖ by linarith)
  rw [norm_zeta_identity (vert_re hu t)]
  exact (mul_le_mul_of_nonneg_left h1 (norm_nonneg _)).trans_eq (by unfold s; ring)

theorem product_341 {u : ℝ} (hu : 0 < u) (t : ℝ) :
    1 ≤ ‖riemannZeta (1+u)‖^3 * ‖riemannZeta (vert u t)‖^4 *
      ‖riemannZeta (vert u (2*t))‖ := by
  have h := DirichletCharacter.norm_LFunction_product_ge_one (1 : DirichletCharacter ℂ 1) hu t
  rw [DirichletCharacter.LFunctionTrivChar,DirichletCharacter.LFunction_modOne_eq,
    DirichletCharacter.LFunction_modOne_eq,norm_mul,norm_mul,norm_pow,norm_pow] at h
  have he : vert u (2*t) = 1+(u:ℂ)+2*Complex.I*t := by unfold vert; push_cast; ring
  rw [he]
  exact h

theorem zeta_product_lower {m : ℕ} (hm : 1 ≤ m) {t u : ℝ} (ht : 1/16 ≤ |t|)
    (hu : 0 < u) (hu1 : u ≤ 1) (he : 2*‖vert u (2*t)-1‖/m ≤ 1) :
    1 ≤ (6/u)^3 * (17 * ‖regularZeta (vert u t)‖)^4 * (68 * zHeight m) := by
  have h2 : (1:ℝ)/16 ≤ |2*t| := by rw [abs_mul,abs_of_pos (by norm_num : (0:ℝ)<2)]; linarith
  have hh : ‖riemannZeta (vert u (2*t))‖ ≤ 68 * zHeight m :=
    (zeta_far hu h2).trans ((mul_le_mul_of_nonneg_left
      (regular_size (vert_re hu _) hm he) (by norm_num : (0:ℝ) ≤ 17)).trans_eq (by ring))
  apply (product_341 hu t).trans
  exact mul_le_mul (mul_le_mul (pow_le_pow_left₀ (norm_nonneg _) (zeta_real_small hu hu1) _)
    (pow_le_pow_left₀ (norm_nonneg _) (zeta_far hu ht) _) (by positivity) (by positivity))
    hh (norm_nonneg _) (by positivity)

end GoldbachCollab.MajorBridge
end
