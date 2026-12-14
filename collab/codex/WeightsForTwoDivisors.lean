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


theorem wtd_crt (b r w d : ℝ) (hb : b ≤ 1/2) (hr : r ≤ 1/4)
    (hw : w ≤ 1/8) (hd : d ≤ 51/1000) :
    74/1000 ≤ 1-b-r-w-d ∧ 8*(1/1000:ℝ) < 74/1000 := by
  constructor <;> linarith

theorem wtd_size (a y g : ℝ) (ha : 27/1000 ≤ a)
    (hs : a = y+g) (hy : y ≤ 1/100) : 1/100 < g := by linarith

theorem wtd_ratio (X Y G E F h : ℝ) (he : E-h < G+X)
    (he' : G+X ≤ E) (hf : F-h < G+Y) (hf' : G+Y ≤ F) :
    F-E+X-h < Y ∧ Y < F-E+X+h := by
  constructor <;> linarith

theorem wtd_single (a u e : ℝ) :
    u*(1/2+e) + (a-1+u*(1/2+e)) = a-1+u*(1+2*e) := by ring

theorem wtd_small_side (a b e : ℝ) :
    (1/2+e)+e+(a-b+e)+(a-1/2+e) = 2*a-b+4*e := by ring

theorem wtd_small_gcd (a u e : ℝ) :
    u*(1/2+e)+u*(1/2+e)+2*(a-1+u*(1/2+e)) =
      2*a-2+2*u*(1+2*e) := by ring

theorem wtd_scale (u t : ℝ) (hu : 1/2 ≤ u) (ht : t ≤ 1) :
    -u+(2*u-1)*t ≤ u-1 := by nlinarith

theorem wtd_large_gcd (a u t e : ℝ) (hu : 1/2 ≤ u) (ht : t ≤ 1) :
    u*(1/2+e)+(-u/2+u*e+t*u)+(a-u/2+u*e+t*(u-1))+
       (a-1+u*(1/2+e)) ≤ 2*a-2+2*u*(1+2*e) := by
  linarith [wtd_scale u t hu ht]

theorem wtd_weight (x y d : ℝ) (h : d ≤ x) (hy : y ≤ 0) :
    0 ≤ (d-x)*y := mul_nonneg_of_nonpos_of_nonpos (sub_nonpos.mpr h) hy

theorem wtd_injective {ι κ : Type*} (S : Finset ι) (R : Finset κ) (f : ι → κ)
    (hf : ∀ i ∈ S, f i ∈ R) (hi : ∀ i ∈ S, ∀ j ∈ S, f i = f j → i = j) :
    S.card ≤ R.card := Finset.card_le_card_of_injOn f hf hi
end GoldbachCollab.MajorBridge
end
