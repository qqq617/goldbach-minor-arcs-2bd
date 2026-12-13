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

theorem asd_sieve (D V g M E N : ℝ) (hv : 0 < V) (hg : 0 < g) :
    (D*V/g*E)*(D/V*g*((V/g)^2+N)*M) =
                   (D^2*V^2/g^2+D^2*N)*E*M := by
  field_simp

theorem asd_energy (U D V L Z : ℝ) (hd : 0 < D) (hv : 0 < V)
    (hu : U=D*V) (hl : L=Real.sqrt V) :
    U*(1+Z/(D*L)) = U+Z*L := by
  subst U L
  have h := Real.sq_sqrt hv.le
  have h' : 0 < Real.sqrt V := Real.sqrt_pos.2 hv
  field_simp
  nlinarith [congrArg (fun t => Z*t) h]

theorem asd_ordinary (d r : ℝ) (hd : 0 < d) :
    d*(1+r/d)=d+r := by
  field_simp

theorem asd_small (B p V : ℝ) (hp : 0 < p) (hv : 0 < V) (h : p ≤ B*V) :
    1/V ≤ B/p := by
  rw [div_le_div_iff₀ hv hp]
  linarith

theorem asd_last (Y S a t B : ℝ) (hy : 0 < Y) (hs : 0 < S)
    (ha : 0 < a) (ht : 0 < t) (hb : 0 < B) :
    (S*Y^2/(a*t))*(B/S)*a/B^2=Y^2/(B*t) := by
  field_simp

theorem asd_final (T S Y X R G v : ℝ) (hs : 0 < S) (hy : 0 < Y)
    (hr : 0 < R) (hg : 0 < G) (hv : 0 < v)
    (ht : T=S*Y) (hx : X=v*R) :
    (Y/v)^2/(S/G)*(X*R)^2/T = Y*R^4*G/S^2 := by
  subst T X
  field_simp

#print axioms asd_sieve
#print axioms asd_energy
#print axioms asd_ordinary
#print axioms asd_small
#print axioms asd_last
#print axioms asd_final

end GoldbachCollab.MajorBridge
end
