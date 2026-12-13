import Mathlib.Analysis.Real.Sqrt
import Mathlib.Data.Int.ModEq
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

noncomputable section
open Finset
namespace GoldbachCollab.MajorBridge

/-! Local identities in the two finite projections and the real cutoff, 422. -/

theorem sectproj_crt (u c U C j b d n : ℤ) (h : u*U+c*C=1+u*c*n) :
    j*d-b*C*d*c = ((j-b)*C*d*c+j*U*d*u) - u*c*(j*d*n) := by
  linear_combination -j*d*h

theorem sectproj_permute (u U c d D i a j : ℤ) (h : u*U=1+c*i) :
    a*(U*D)+j*U*(u*d) = a*U*D+j*d+c*(j*i*d) := by
  linear_combination j*d*h

theorem sectproj_both (p q m n : ℝ) :
    m*n = p*n + (m-p)*q + (m-p)*(n-q) := by ring

theorem sectproj_argument (D F c j J : ℝ) (hd : 0 < D) (hf : 0 < F)
    (hc : 0 < c) (hj : 0 < J) :
    (j*D/(F*c))/(D*J/(F*c)) = j/J := by
  field_simp

theorem sectproj_fourier (D F c u : ℝ) (hu : 0 < u) (hf : 0 < F) (hc : 0 < c) :
    u*D/F/(u*c) = D/(F*c) := by field_simp

theorem sectproj_width (D F S R G : ℝ) (hd : 0 < D) (hf : 0 < F)
    (hs : 0 < S) (hr : 0 < R) :
    D*(S*R*G)/(F*(D*S*R)) = G/F := by field_simp

theorem sectproj_cutoff (S H T F z : ℝ) (he : S=F*T)
    (hh : 0 < H) (hf : 0 < F) :
    ((T/H*z)/F)*(S*H) = T^2*z := by
  rw [he]
  field_simp

theorem sectproj_count (G R F : ℝ) (hg : 0 < G) (hr : G ≤ R)
    (hf : 0 < F) :
    G/R*(1+R/G)*(G/F) ≤ 2*(G/F) := by
  have hR : 0 < R := by linarith
  have h₁ : G/R ≤ 1 := by rw [div_le_iff₀ hR]; linarith
  have h₂ : G/R*(1+R/G) = G/R + 1 := by field_simp
  rw [h₂]
  exact mul_le_mul_of_nonneg_right (by linarith) (by positivity)

theorem sectproj_range (x y z p e g δ : ℝ)
    (hx : 0.22999 ≤ x) (hy : 0.22999 ≤ y) (hz : 0.22999 ≤ z)
    (hp : 0.49999 ≤ p) (he : 0.06249 ≤ e) (he' : e ≤ 0.0625)
    (hg : 0 ≤ g) (hd : δ ≤ 0.0001) :
    let f := 1-y-z-p-g
    let h := 2*(p+e)+f-1
    0.02485 ≤ x-f-h-δ ∧ f-(e-g) ≤ -0.02246 ∧
      f-(x-f-h-δ) ≤ 0.01518 := by
  dsimp only
  refine ⟨?_, ?_, ?_⟩ <;> linarith

theorem sectproj_center (g δ : ℝ) :
    (0.23+0.0625-g)+(0.025+2*g-δ) = 0.3175+g-δ ∧
    (0.23+0.0625-g)+(0.04-g) = 0.3325-2*g ∧
    (0.04-g)-(0.025+2*g-δ) = 0.015-3*g+δ := by
  refine ⟨?_, ?_, ?_⟩ <;> ring

end GoldbachCollab.MajorBridge
end
