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

/- Finite identities for the first square in 432. -/

theorem shdisp_class (m l p X Y b : ℤ) (hd : X-Y=l*b)
    (h : l*p ∣ m*X-m*Y) (hl : l ≠ 0) (hp : ∃ u v : ℤ, u*p+v*m=1) :
    p ∣ b := by
  rcases h with ⟨i,hi⟩
  have he : m*b=p*i := by
    apply mul_left_cancel₀ hl
    linear_combination hi - m*hd
  rcases hp with ⟨u,v,huv⟩
  refine ⟨u*b + v*i,?_⟩
  linear_combination v*he - b*huv

theorem shdisp_freq (j z b a : ℤ) (h : a ∣ j) : a ∣ -z*j*b := by
  rcases h with ⟨k,hk⟩
  refine ⟨-z*k*b,?_⟩
  linear_combination -z*b*hk

theorem shdisp_gap (x y z π₀ η γ : ℝ)
    (hx : 22999/100000 ≤ x) (hxy : x ≤ y) (hyz : y ≤ z)
    (hz : z ≤ 23001/100000) (hp : 49999/100000 ≤ π₀) (hp' : π₀ ≤ 1/2)
    (he : 6249/100000 ≤ η) (he' : η ≤ 625/10000)
    (hg : 0 ≤ γ) (hg' : γ ≤ 51/10000) :
    let f := 1-y-z-π₀-γ-16/1000
    let h := 2*(π₀+η+16/1000)+f-1
    1886/100000 ≤ f ∧ f ≤ 2403/100000 ∧ 1758/10000 ≤ h ∧
    h ≤ 18103/100000 ∧ f+3/100 < η-γ ∧ 2*f+h-x ≤ -9/10000 ∧
    16/1000+3/2*(1-y-z+η-γ)-1 ≤ -8/100 := by
  dsimp
  refine ⟨?_,?_,?_,?_,?_,?_,?_⟩ <;> linarith

theorem shdisp_mixed (N M R B P T : ℝ)
    (hn : 0 < N) (hm : 0 < M) (hr : 0 < R) (hb : 0 < B) (ht : 0 < T) :
    N^2*R^2*P/(M*N^2/B) * (M/(T*B^2*R^2)) * (T*B*R/M)=P*R/M := by
  field_simp

theorem shdisp_split (X Y : ℝ) : (X-Y)^2 ≤ 2*X^2+2*Y^2 := by
  nlinarith [sq_nonneg (X+Y)]

theorem shdisp_take_difference (E E₀ V V₀ D : ℝ)
    (hv : |V-2*E| ≤ D) (hv₀ : |V₀-2*E₀| ≤ D)
    (h₀ : V₀ ≤ D) (hm : E-E₀ ≤ D) : V ≤ 5*D := by
  linarith [(abs_le.mp hv).2, (abs_le.mp hv₀).1]

theorem shdisp_reverse (E V D : ℝ) (hv : |V-2*E| ≤ D)
    (hp : 0 ≤ V) (hu : V ≤ D) : |E| ≤ D := by
  have h := abs_le.mp hv
  rw [abs_le]
  constructor <;> linarith

end GoldbachCollab.MajorBridge
end
