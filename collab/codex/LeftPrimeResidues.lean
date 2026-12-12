import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Data.Nat.ModEq
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace GoldbachCollab.LeftPrimeResidues

theorem classMajorant {ι : Type} [Fintype ι] (w : ι → ℚ) (i : ι) :
    w i ^ 2 ≤ ∑ j, w j ^ 2 := by
  exact Finset.single_le_sum (f := fun j => w j ^ 2) (fun j _ => sq_nonneg (w j))
    (Finset.mem_univ i)

theorem sameClass {s t j d c m : ℕ} (hd : m.Coprime d)
    (hs : d*s ≡ c [MOD m*j]) (ht : d*t ≡ c [MOD m*j]) :
    s ≡ t [MOD m] := by
  exact Nat.ModEq.cancel_left_of_coprime hd
    (Nat.ModEq.of_dvd (dvd_mul_right m j) (hs.trans ht.symm))

theorem scales {d s p e m : ℚ}
    (hd : 283/1000 ≤ d) (hd' : d ≤ 316/1000)
    (hs : 199/1000 ≤ s) (hs' : s ≤ 201/1000)
    (hp : 479/1000 ≤ p) (hp' : p ≤ 481/1000)
    (he : 59/1000 ≤ e) (he' : e ≤ 61/1000)
    (hm : d+s+m=1) :
    1/1000 ≤ d+s-p ∧ d+s-p ≤ 38/1000 ∧
    79/1000 ≤ p+2*e-m ∧ p+2*e-m ≤ 120/1000 ∧
    e+(d+s+e)/2-m ≤ -(133/1000) := by
  constructor
  · linarith
  constructor
  · linarith
  constructor
  · linarith
  constructor <;> linarith

theorem scalesAfterProjection (g b s h : ℚ) :
    g+(b+s)+b+s+h-(2*b+3*s-g) = 2*g+h-s ∧
    2*s+(b+s)+s/2+h-(2*b+3*s-g) = g+h+s/2-b := by
  constructor <;> ring

theorem diagonal {g h s : ℚ} (hg : g ≤ 38/1000)
    (hh : h ≤ 120/1000) (hs : 199/1000 ≤ s) :
    2*g+h-s ≤ -(3/1000) := by linarith

theorem shortFrequencies {h s : ℚ} (hh : 79/1000 ≤ h)
    (hs : s ≤ 201/1000) :
    (7/32)*(h+s)-h < -(17/1000) := by linarith

theorem spectral {d s g p e m : ℚ} (hd : d ≤ 316/1000)
    (hs : s ≤ 201/1000) (he : e ≤ 61/1000)
    (hm : m+d+s=1) (hg : g ≤ d+s-p) :
    7/64+g+(p+2*e-m)+s/2-(d+e)+(7/64)*(d+s-p-g) ≤ -(11125/1000000) := by
  linarith

end GoldbachCollab.LeftPrimeResidues

#print axioms GoldbachCollab.LeftPrimeResidues.classMajorant
#print axioms GoldbachCollab.LeftPrimeResidues.sameClass
#print axioms GoldbachCollab.LeftPrimeResidues.scales
#print axioms GoldbachCollab.LeftPrimeResidues.scalesAfterProjection
#print axioms GoldbachCollab.LeftPrimeResidues.diagonal
#print axioms GoldbachCollab.LeftPrimeResidues.shortFrequencies
#print axioms GoldbachCollab.LeftPrimeResidues.spectral
