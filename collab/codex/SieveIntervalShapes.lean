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


abbrev siInterval := Nat × Nat

def siIntervalsI : List siInterval :=
  [(5810,6030),(6810,7930),(8720,9030),(13480,14180),(14970,15270),
   (19720,20030),(29965,30280)]

def siIntervalsII : List siInterval :=
  [(4510,5430),(6710,7730),(11360,11680),(12960,13980),
   (20420,21030),(28965,29580)]

def siIndex (xs : List siInterval) : List (Nat × siInterval) :=
  (List.range xs.length).zip xs

def siEdges (xs : List siInterval) : List (Nat × Nat × Nat) :=
  (siIndex xs).flatMap fun a =>
    (siIndex xs).flatMap fun b =>
      (siIndex xs).filterMap fun c =>
        if a.1 ≤ b.1 ∧ a.2.1+b.2.1 ≤ c.2.2 ∧ c.2.1 ≤ a.2.2+b.2.2
        then some (a.1,b.1,c.1) else none

def siPairs (xs : List siInterval) : List (Nat × Nat) :=
  (siIndex xs).flatMap fun a =>
    (siIndex xs).filterMap fun b =>
      if a.1 ≤ b.1 ∧ a.2.1+b.2.1 ≤ 50000 ∧ 49995 ≤ a.2.2+b.2.2
      then some (a.1,b.1) else none

theorem si_edges_one :
    siEdges siIntervalsI = [(0,1,3),(0,2,4),(0,3,5),(1,1,3),(1,1,4),(4,4,6)] := by
  decide +kernel

theorem si_edges_two :
    siEdges siIntervalsII = [(0,1,2),(0,1,3),(1,1,3),(1,3,4)] := by
  decide +kernel

theorem si_pairs_one : siPairs siIntervalsI = [(5,6)] := by
  decide +kernel

theorem si_pairs_two : siPairs siIntervalsII = [(4,5)] := by
  decide +kernel

theorem si_bands (x y t l r a b c d : ℝ)
    (h₁ : a ≤ x) (h₂ : x ≤ b) (h₃ : c ≤ y) (h₄ : y ≤ d)
    (ht : x+y = t) (hl : l ≤ t) (hr : t ≤ r) :
    a+c ≤ r ∧ l ≤ b+d := by
  exact ⟨by linarith, by linarith⟩

theorem si_merge (x y z n : ℝ) (hx : x ≤ y) (hy : y ≤ z)
    (hs : x+y+z ≤ n) (hn : n ≤ 50000) :
    x+y ≤ 100000/3 := by
  linarith

theorem si_cross_one (x y t : ℝ) (hx : 5810 ≤ x) (hx' : x ≤ 7930)
    (hy : 14970 ≤ y) (hy' : y ≤ 15270)
    (ht : 49995 ≤ t) :
    20030 < x+y ∧ x+y ≤ t/2 := by
  exact ⟨by linarith,by linarith⟩

theorem si_cross_two (x y t : ℝ) (hx : 4510 ≤ x) (hx' : x ≤ 5430)
    (hy : 28965 ≤ y) (hy' : y ≤ 29580)
    (ht : 49995 ≤ t) (ht' : t ≤ 50000) :
    13980 < t-(x+y) ∧ t-(x+y) < 20420 := by
  exact ⟨by linarith,by linarith⟩

theorem si_cancel (ι : Type) (s : Finset ι) (m : ι → ℤ) (f : ι → ℝ)
    (p F : ℝ) (hp : 0 ≤ p) :
    ∑ i ∈ s, ((if f i ≤ F then m i else 0) - (if f i+p ≤ F then m i else 0)) =
    ∑ i ∈ s, (if F-p < f i ∧ f i ≤ F then m i else 0) := by
  apply sum_congr rfl
  intro i _
  by_cases h : f i+p ≤ F
  · have h₁ : f i ≤ F := by linarith
    have h₂ : ¬ F-p < f i := by linarith
    simp [h,h₁,h₂]
  · have h₂ : F-p < f i := by linarith
    simp [h,h₂]

#print axioms si_edges_one
#print axioms si_edges_two
#print axioms si_pairs_one
#print axioms si_pairs_two
#print axioms si_bands
#print axioms si_merge
#print axioms si_cross_one
#print axioms si_cross_two
#print axioms si_cancel

end GoldbachCollab.MajorBridge
end
