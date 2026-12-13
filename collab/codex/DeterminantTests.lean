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


/-! Integer and scale checks for the selected determinants in 425. -/

theorem dtest_det (c d s t k Y Y' Z a l : ℤ)
    (hz : Z=s*Y) (ht : Z-k*c=t*Y') (ha : c*l-d*Z=a) :
    d*s*Y+a=c*l ∧ d*t*Y'+a=c*(l-k*d) := by
  constructor
  · linear_combination -ha - d*hz
  · linear_combination -ha - d*ht

theorem dtest_unique (c s t k j Y Y' : ℤ) (hc : c ≠ 0)
    (h : s*Y-t*Y'=k*c) (h' : s*Y-t*Y'=j*c) : k=j :=
  mul_right_cancel₀ hc (h.symm.trans h')

theorem dtest_count (b k m n s t i : ℤ)
    (h : b*k*m-s*n=t*i) :
    b*k*m-(s-t)*n=t*(i+n) := by linear_combination h

theorem dtest_ratio (b k m n d h j : ℤ)
    (hc : h*m+j*n=1) (he : b*k*m=d*n) :
    n ∣ b*k := by
  refine ⟨h*d+j*b*k, ?_⟩
  linear_combination -b*k*hc + h*he

theorem dtest_keep (M G m n : ℝ) (hn : 0 < |n|)
    (hg : |n| ≤ G) (ht : |m*n| ≤ M → G < |n|) :
    M / |n| < |m| := by
  rw [div_lt_iff₀ hn, ← abs_mul]
  exact lt_of_not_ge (fun h => (not_lt_of_ge hg) (ht h))

theorem dtest_covar (x y k : ℝ) :
    (x-k)*(y-k) = x*y-k^2-k*(x-k)-k*(y-k) := by ring

theorem dtest_mass (S T F N D R : ℝ) (hf : 0<F) (he : S=F*T) :
    S*T*R^2*(N*D/F)=(N*R)*(D*R)*T^2 := by
  rw [he]
  field_simp

theorem dtest_sparse (S T F V b : ℝ) (hf : 0<F) (he : S=F*T) :
    S*T*(V/F*b)=S*T*V/F*b ∧ T*V*(T*b)=S*T*V/F*b := by
  rw [he]
  constructor <;> field_simp

theorem dtest_rect (S H V F B M N : ℝ)
    (hh : 0<H) (hn : 0<N)
    (he : H*V=S) (hm : M^2=S*H/F*B) (hn' : N^2=V/F*B)
    (hM : 0<M) :
    M/N=H := by
  have h : M^2=(H*N)^2 := by rw [hm, he.symm, mul_pow, hn']; ring
  rw [div_eq_iff hn.ne']
  exact (sq_eq_sq₀ hM.le (by positivity : 0≤H*N)).mp h

theorem dtest_linear (x y z p e g : ℝ)
    (hx : x≤0.23001) (hy : 0.22999≤y) (hz : 0.22999≤z)
    (he : e≤0.0625) (hg : 0≤g) :
    let w := 1-x-y-z
    let f := x+w-p-g
    let h := 2*(p+e)+f-1
    f+h-w+1/4-x/2-(e-g)/2 ≤ -0.001225 := by
  dsimp only
  linarith

theorem dtest_box (x y z p e g : ℝ)
    (hx : x≤0.23001) (hx' : 0.22999≤x)
    (hy : 0.22999≤y) (hz : 0.22999≤z)
    (hp : p≤0.5) (he : e≤0.0625) (hg : 0≤g) :
    let f := 1-y-z-p-g
    let h := 2*(p+e)+f-1
    let M := (x+h-f)/2-0.0006
    let N := (x-h-f)/2-0.0006
    let G := x-h-f-0.001
    M ≤ 0.176905 ∧ N-G ≤ -0.012075 ∧
      M+N=x-f-0.0012 ∧ 0.02395 ≤ G := by
  dsimp only
  refine ⟨?_, ?_, ?_, ?_⟩ <;> linarith

end GoldbachCollab.MajorBridge
end
