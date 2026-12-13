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


/- External denominator and the three frequency ranges in 436. -/

theorem dld_matrix (p x t d z : ℤ) (he : x*t*d-p*z=1) :
    (x*t)*(d*t)-z*(p*t)=t := by linear_combination t*he

theorem dld_coset (s b t d f : ℤ) :
    s*t ∣ t*((b*s)*f-s*d) := by
  refine ⟨b*f-d, ?_⟩
  ring

theorem dld_inverse (a t p e l x d : ℤ) (hx : x*a*t ≡ l*e [ZMOD p])
    (hd : x*t*d ≡ 1 [ZMOD p]) : l*e*d ≡ a [ZMOD p] := by
  refine (hx.symm.mul_right d).trans ?_
  rw [show x*a*t*d=x*t*d*a by ring]
  simpa only [one_mul] using hd.mul_right a

theorem dld_class (a t h b s w e n : ℤ) (he : a*h*t-b*w*s=e*n) :
    a*t*h ≡ e*n [ZMOD b*s] := by
  rw [Int.modEq_iff_dvd]
  refine ⟨-w, ?_⟩
  linear_combination -he

theorem dld_lengths (P H S e : ℝ) (hp : 0 < P) (hh : 0 < H) (hs : 0 < S)
    (he : 0 < e) :
    let Y := P*H*S/e
    let M := S*(P*S/H)*e
    P^2*S^3/Y=M ∧ S^3/Y=M/P^2 ∧ S^2/Y=M/(P^2*S) := by
  dsimp
  refine ⟨?_,?_,?_⟩ <;> field_simp

theorem dld_weights (P H S e : ℝ) (hp : 0 < P) (hh : 0 < H) (hs : 0 < S)
    (he : 0 < e) :
    let Y := P*H*S/e
    let M := S*(P*S/H)*e
    Y^2/((P*S)^2*(P^2*S^3))=S/M^2 ∧ Y^2/((P*S)^2*S^3)=P^2*S/M^2 ∧
      Y^2/((P*S)^2*S^2)=(H/(S*e))^2 ∧
      (H/(S*e))^2*(M/(P^2*S))=H/(P*S*e) := by
  dsimp
  refine ⟨?_,?_,?_,?_⟩ <;> field_simp

theorem dld_sum (P R S e T : ℝ) (hp : 0 < P) (hr : 0 < R) (hs : 0 < S)
    (he : 0 < e) :
    let M := S*R*e
    S*T*R/M^2=(T/M)/e ∧
      P^2*S*T*(R/P)/M^2=(T/(M/P^2))/(P*e) ∧
      M^2/(e*S^3)=R^2*e/S := by
  dsimp
  refine ⟨?_,?_,?_⟩ <;> field_simp

theorem dld_hecke (r s f e : ℝ) (hr : 809/10000 ≤ r) (hr' : r ≤ 862/10000)
    (hs : 22999/100000 ≤ s) (hs' : s ≤ 23001/100000)
    (hf : f ≤ 2403/100000) (he : e ≤ 7/100) :
    s+r+e ≤ 38622/100000 ∧ s < 25/32*(s+r) ∧
    s < 16/1000+25/32*(s+r-32/1000) ∧
    f+2*r+e/2-s ≤ 144/100000 := by
  refine ⟨?_,?_,?_,?_⟩ <;> linarith

end GoldbachCollab.MajorBridge
end
