import Mathlib.Algebra.Order.Field.Rat
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

namespace GoldbachCollab.FifthOrderPrimeWindow

theorem largePrime {b p : ℚ} (hb : b ≤ 481/1000) (hp : 241/1000 < p)
    (hl : 135/1000 < b-p) : 135/1000 ≤ b-p ∧ b-p ≤ 241/1000 := by
  constructor <;> linarith

theorem prefixComplement {b x : ℚ} (h : 479/1000 ≤ b) (hb : b ≤ 481/1000)
    (hl : 241/1000 < x) (hu : x < 270/1000) :
    135/1000 ≤ b-x ∧ b-x ≤ 241/1000 := by constructor <;> linarith

theorem shortPairs {a x y z t w e : ℚ} (ha : 199/1000 ≤ a)
    (ha' : a ≤ 201/1000) (hx : 134/1000 < x)
    (hxy : x ≤ y) (hyz : y ≤ z) (hzt : z ≤ t) (htw : t ≤ w)
    (h : 799/1000 ≤ x+y+z+t+w) (h' : x+y+z+t+w ≤ 801/1000)
    (h5 : t+w ≤ 348/1000) (he : 59/1000 ≤ e) (he' : e ≤ 61/1000) :
    349/1000 ≤ a+z ∧ a+z ≤ 375/1000 ∧
    333/1000 ≤ a+x ∧ a+x ≤ 3612/10000 ∧
    3595/10000 ≤ y+z+e ∧ y+z+e ≤ 3945/10000 := by
  constructor
  · linarith
  constructor
  · linarith
  constructor
  · linarith
  constructor
  · linarith
  constructor <;> linarith

def Margins (b s : ℚ) : Prop :=
  5/10000 ≤ b+s-542/1000 ∧ 1/1000 ≤ 1-2*b-s ∧
  5425/1000000 ≤ 2-7/64-b-542/1000-4*s-max 0 (1/4-s)

theorem rectangle {bl bu sl su b s : ℚ} (hl : bl ≤ b) (hu : b ≤ bu)
    (hs : sl ≤ s) (hs' : s ≤ su) (h1 : 5/10000 ≤ bl+sl-542/1000)
    (h2 : 1/1000 ≤ 1-2*bu-su)
    (h3 : 5425/1000000 ≤ 2-7/64-bu-542/1000-3*su-1/4)
    (h4 : su ≤ 1/4) : Margins b s := by
  unfold Margins
  rw [max_eq_right (show (0 : ℚ) ≤ 1/4-s by linarith)]
  constructor
  · linarith
  constructor <;> linarith

theorem row1 {b σ : ℚ} (hl : 3490/10000 ≤ b) (hu : b ≤ 3750/10000)
    (hs : 1940/10000 ≤ σ) (ht : σ ≤ 2310/10000) : Margins b σ := by
  apply rectangle hl hu hs ht <;> norm_num

theorem row2 {b σ : ℚ} (hl : 3330/10000 ≤ b) (hu : b ≤ 3612/10000)
    (hs : 2290/10000 ≤ σ) (ht : σ ≤ 2440/10000) : Margins b σ := by
  apply rectangle hl hu hs ht <;> norm_num

theorem row3 {b σ : ℚ} (hl : 3595/10000 ≤ b) (hu : b ≤ 3945/10000)
    (hs : 1830/10000 ≤ σ) (ht : σ ≤ 2100/10000) : Margins b σ := by
  apply rectangle hl hu hs ht <;> norm_num

theorem row4 {b σ : ℚ} (hl : 3330/10000 ≤ b) (hu : b ≤ 3612/10000)
    (hs : 2100/10000 ≤ σ) (ht : σ ≤ 2410/10000) : Margins b σ := by
  apply rectangle hl hu hs ht <;> norm_num

theorem covering {x : ℚ} (hl : 135/1000 ≤ x) (hu : x ≤ 241/1000) :
    (135/1000 ≤ x ∧ x ≤ 170/1000) ∨ (170/1000 ≤ x ∧ x ≤ 183/1000) ∨
    (183/1000 ≤ x ∧ x ≤ 210/1000) ∨ (210/1000 ≤ x ∧ x ≤ 241/1000) := by
  rcases le_total x (170/1000) with h|h
  · exact Or.inl ⟨hl,h⟩
  right
  rcases le_total x (183/1000) with i|i
  · exact Or.inl ⟨h,i⟩
  right
  rcases le_total x (210/1000) with j|j
  · exact Or.inl ⟨i,j⟩
  exact Or.inr ⟨j,hu⟩

end GoldbachCollab.FifthOrderPrimeWindow

#print axioms GoldbachCollab.FifthOrderPrimeWindow.largePrime
#print axioms GoldbachCollab.FifthOrderPrimeWindow.prefixComplement
#print axioms GoldbachCollab.FifthOrderPrimeWindow.shortPairs
#print axioms GoldbachCollab.FifthOrderPrimeWindow.rectangle
#print axioms GoldbachCollab.FifthOrderPrimeWindow.row1
#print axioms GoldbachCollab.FifthOrderPrimeWindow.row2
#print axioms GoldbachCollab.FifthOrderPrimeWindow.row3
#print axioms GoldbachCollab.FifthOrderPrimeWindow.row4
#print axioms GoldbachCollab.FifthOrderPrimeWindow.covering
