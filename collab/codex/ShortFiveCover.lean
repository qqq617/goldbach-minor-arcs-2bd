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

/- Real coordinates in millionths. Indices a,b,c,d,k are the five sorted
   left labels. p,e are the two original right exponents, j the divisor. -/
def sfiveMark (s f q : ℝ) : Prop :=
  150 ≤ f ∧ 3*f+2*q-s ≤ 999800 ∧ 4*q+5*f+2*s ≤ 2999200 ∧
  201*s ≤ 134*(999800-q-f) ∧
  201*s+10*s-27*(2*q+f-1000000) ≤ 134*(999800-q-f) ∧
  201*s+20*s-67*(2*q+f-1000000) ≤ 134*(999800-q-f)

def sfiveWindow (n b t q : ℝ) : Prop :=
  n+q ≤ 999800 ∧ q+150 ≤ b+t ∧ 2*b+t ≤ 999800 ∧ 2*b+2*t+q ≤ 1999800

def sfiveW398 (n b t q : ℝ) : Prop :=
  sfiveWindow n b t q ∧ b+q ≤ 995000 ∧ t ≤ 250000

def sfiveW307 (n b t q : ℝ) : Prop :=
  sfiveWindow n b t q ∧
  7000000 ≤ 96*(1999800-b-q-4*t) ∧ 21000000 ≤ 96*(3*(1999800-b-q)-8*t-1000000)

def sfiveW389 (n b t q : ℝ) : Prop :=
  sfiveWindow n b t q ∧ 2000000 ≤ t+2*b+2*q ∧ 2*t ≤ 3*(q-b) ∧
  4*t+b+q ≤ 1999800 ∧ 2*t+b+q ≤ 1499800 ∧
  62*t ≤ 17*999800 ∧ 28*t ≤ 17*499800


def sfiveDilate (s f q u v : ℝ) : Prop :=
  let t := u*f
  let h := 2*q+f-1000000
  100*v ≤ t ∧ 2*t ≤ v*(f-100) ∧ f ≤ 133500 ∧ 3*t ≤ v*133500 ∧
  3*t ≤ v*(1999700-3*q-3*f) ∧ 8*t ≤ v*(s-100) ∧
  4*t ≤ v*(h-100) ∧ 25*t ≤ v*(25*h-7*s-2500) ∧
  23*t ≤ v*(9*(s-h)-1600) ∧ 6*t ≤ v*(8*q-4000000-s-400) ∧
  v*(2*f+h-s+100) ≤ t ∧ t ≤ v*(q-2*h-100) ∧
  v*(5*f+8*h-4*q+1000000-2*s+400) ≤ t ∧
  3*s ≤ 2*(999900-q-f) ∧ v*(4*q+5*f+2*s-2999600) ≤ t

def sfiveShortA (s f q : ℝ) : Prop :=
  150 ≤ f ∧ 3*(q+f) ≤ 1999600 ∧ 3*f+2*q-s ≤ 999800 ∧
  7000000 ≤ 64*(2*(999800-q-f)-3*s) ∧
  7000000 ≤ 64*(2*(999800-q-f)-2*s-250000)

def sfiveShortB (s f q : ℝ) : Prop :=
  150 ≤ f ∧ 3*(q+f) ≤ 1999600 ∧ 3*f+2*q-s ≤ 999800 ∧
  7000000 ≤ 96*(2*(999800-q-f)-3*s) ∧
  7000000+128*(250000-s) ≤ 96*(2*(999800-q-f)-3*s)

def sfiveSmall (a b c d k : ℝ) : Prop :=
  488050 ≤ a+k ∧ c+k ≤ 511950 ∧ b+c+d ≤ 511950

def sfiveBase (a b c d k p e q j : ℝ) : Prop :=
  a+b+c+d+k = 1000000 ∧ 139380 ≤ a ∧ a ≤ b ∧ b ≤ c ∧ c ≤ d ∧
  d ≤ k ∧ 274750 ≤ k ∧ k ≤ 354600 ∧ c+d ≤ 374600 ∧
  c+d ≤ q-138880 ∧ k+d ≤ q+200 ∧ b+c+d ≤ q+200 ∧ d ≤ 277400 ∧
  q = p+e ∧ 529000 ≤ q ∧ q ≤ 562500 ∧ p ≤ 500000 ∧ e ≤ 62500 ∧
  466500 ≤ p ∧ 2*j ≤ p

set_option maxRecDepth 12000 in
set_option maxHeartbeats 100000000 in
theorem sfive_branch_0 (a b c d k p e q j : ℝ)
    (h : sfiveBase a b c d k p e q j)
    (hshort : 1000000+4*p+e ≤ 21*a+300)
    (hp : p ≤ 3*a) (hj : p ≤ 3*j+1500)
    (hmid : 502000 ≤ d+k) :
    sfiveShortA (b+e) (b+k-p) q ∨
    sfiveMark b (b+c+d-q) q ∨
    sfiveShortA (c+e) (c+k-p) q ∨
    sfiveMark d (k+d-p) q ∨
    sfiveW307 (a+b) (a+b+e) j q ∨
    sfiveW307 (a+d) (a+d) j q ∨
    sfiveW398 (b+d) (b+d) (j+e) q := by
  unfold sfiveBase at h
  rcases h with ⟨h0,h1,h2,h3,h4,h5,h6,h7,h8,h9,h10,h11,h12,h13,h14,h15,h16,h17,h18,h19⟩
  rcases le_total (p+150) (b+k) with c0|c0
  · left; unfold sfiveShortA
    repeat' apply And.intro
    all_goals linarith
  · rcases le_total (p+e+150) (b+c+d) with c1|c1
    · right; left; unfold sfiveMark
      repeat' apply And.intro
      all_goals linarith
    · rcases le_total (p+150) (k+c) with c2|c2
      · iterate 2 right
        left; unfold sfiveShortA
        repeat' apply And.intro
        all_goals linarith
      · rcases le_total (3*k+2*e+2*d) (p+999800) with c3|c3
        · iterate 3 right
          left; unfold sfiveMark
          repeat' apply And.intro
          all_goals linarith
        · rcases le_total (p+150) (a+b+j) with c4|c4
          · rcases le_total (2*a+2*b+2*e+j) (999800) with c5|c5
            · iterate 4 right
              left; unfold sfiveW307 sfiveWindow
              repeat' apply And.intro
              all_goals linarith
            · iterate 5 right
              left; unfold sfiveW307 sfiveWindow
              repeat' apply And.intro
              all_goals linarith
          · iterate 6 right
            unfold sfiveW398 sfiveWindow
            repeat' apply And.intro
            all_goals linarith

set_option maxRecDepth 12000 in
set_option maxHeartbeats 100000000 in
theorem sfive_branch_1 (a b c d k p e q j : ℝ)
    (h : sfiveBase a b c d k p e q j)
    (hshort : 1000000+4*p+e ≤ 21*a+300)
    (hp : 3*a ≤ p) (hj : a ≤ j+500)
    (hmid : 502000 ≤ d+k) :
    sfiveShortA (b+e) (b+k-p) q ∨
    sfiveMark c (k+c-p) q ∨
    sfiveShortB (c+e) (c+k-p) q ∨
    sfiveDilate c (a+c+d-p) q 1 3 ∨
    sfiveMark d (k+d-p) q ∨
    sfiveShortA d (d+k-q) q ∨
    sfiveMark a (a-j) q ∨
    sfiveW398 (a+d) (a+d) j q ∨
    sfiveW398 (a+d) (a+d) (j+e) q ∨
    sfiveW307 (c+d) (c+d) (j+e) q ∨
    sfiveW307 k (k+e) j q ∨
    sfiveShortA (b+e) (b+c+d-p) q ∨
    sfiveSmall a b c d k := by
  unfold sfiveBase at h
  rcases h with ⟨h0,h1,h2,h3,h4,h5,h6,h7,h8,h9,h10,h11,h12,h13,h14,h15,h16,h17,h18,h19⟩
  rcases le_total (p+150) (b+k) with c0|c0
  · left; unfold sfiveShortA
    repeat' apply And.intro
    all_goals linarith
  · rcases le_total (p+150) (k+c) with c1|c1
    · rcases le_total (3*k+2*e+2*c) (p+999800) with c2|c2
      · right; left; unfold sfiveMark
        repeat' apply And.intro
        all_goals linarith
      · rcases le_total (6*k+15*e+15*c) (5780050) with c3|c3
        · rcases le_total (6*k+11*e+11*c) (4780050) with c4|c4
          · iterate 2 right
            left; unfold sfiveShortB
            repeat' apply And.intro
            all_goals linarith
          · iterate 3 right
            left; simp only [sfiveDilate]
            repeat' apply And.intro
            all_goals linarith
        · iterate 3 right
          left; simp only [sfiveDilate]
          repeat' apply And.intro
          all_goals linarith
    · rcases le_total (3*k+2*e+2*d) (p+999800) with c2|c2
      · iterate 4 right
        left; unfold sfiveMark
        repeat' apply And.intro
        all_goals linarith
      · rcases le_total (p+e+150) (k+d) with c3|c3
        · iterate 5 right
          left; unfold sfiveShortA
          repeat' apply And.intro
          all_goals linarith
        · rcases le_total (j+150) (a) with c4|c4
          · iterate 6 right
            left; unfold sfiveMark
            repeat' apply And.intro
            all_goals linarith
          · rcases le_total (p+e+150) (a+j+d) with c5|c5
            · iterate 7 right
              left; unfold sfiveW398 sfiveWindow
              repeat' apply And.intro
              all_goals linarith
            · rcases le_total (e+j) (250000) with c6|c6
              · rcases le_total (p+150) (a+j+d) with c7|c7
                · iterate 8 right
                  left; unfold sfiveW398 sfiveWindow
                  repeat' apply And.intro
                  all_goals linarith
                · rcases le_total (p+150) (j+c+d) with c8|c8
                  · iterate 9 right
                    left; unfold sfiveW307 sfiveWindow
                    repeat' apply And.intro
                    all_goals linarith
                  · rcases le_total (p+150) (b+c+d) with c9|c9
                    · iterate 11 right
                      left; unfold sfiveShortA
                      repeat' apply And.intro
                      all_goals linarith
                    · iterate 12 right
                      unfold sfiveSmall
                      repeat' apply And.intro
                      all_goals linarith
              · rcases le_total (2*k+2*e+j) (999800) with c7|c7
                · iterate 10 right
                  left; unfold sfiveW307 sfiveWindow
                  repeat' apply And.intro
                  all_goals linarith
                · rcases le_total (p+150) (b+c+d) with c8|c8
                  · iterate 11 right
                    left; unfold sfiveShortA
                    repeat' apply And.intro
                    all_goals linarith
                  · iterate 12 right
                    unfold sfiveSmall
                    repeat' apply And.intro
                    all_goals linarith

set_option maxRecDepth 12000 in
set_option maxHeartbeats 100000000 in
theorem sfive_branch_2 (a b c d k p e q j : ℝ)
    (h : sfiveBase a b c d k p e q j)
    (hshort : 1000000+4*p+e ≤ 21*a+300)
    (hp : p ≤ 3*a) (hj : p ≤ 3*j+1500)
    (hmid : 502000 ≤ a+b+c) :
    sfiveMark b (b+c+d-q) q ∨
    sfiveMark c (a+b+c-p) q ∨
    sfiveShortB (a+e) (a+b+c-p) q ∨
    sfiveW307 (a+b) (a+b) j q ∨
    sfiveW307 (a+d) (a+d) j q ∨
    sfiveMark a (a-j) q ∨
    sfiveW307 k (k+e) j q ∨
    sfiveW307 (c+d) (c+d) j q ∨
    sfiveW389 (a+b) (a+b) (j+e) q ∨
    sfiveW398 (b+d) (b+d) (j+e) q := by
  unfold sfiveBase at h
  rcases h with ⟨h0,h1,h2,h3,h4,h5,h6,h7,h8,h9,h10,h11,h12,h13,h14,h15,h16,h17,h18,h19⟩
  rcases le_total (p+e+150) (b+c+d) with c0|c0
  · left; unfold sfiveMark
    repeat' apply And.intro
    all_goals linarith
  · rcases le_total (2*e+2000200) (3*k+p+c+3*d) with c1|c1
    · right; left; unfold sfiveMark
      repeat' apply And.intro
      all_goals linarith
    · rcases le_total (e+2000200) (a+3*k+p+3*d) with c2|c2
      · rcases le_total (5*a+11*e+1219950) (6*k+6*d) with c3|c3
        · iterate 2 right
          left; unfold sfiveShortB
          repeat' apply And.intro
          all_goals linarith
        · rcases le_total (j+150) (a) with c4|c4
          · iterate 5 right
            left; unfold sfiveMark
            repeat' apply And.intro
            all_goals linarith
          · rcases le_total (p+e+150) (a+b+j) with c5|c5
            · iterate 3 right
              left; unfold sfiveW307 sfiveWindow
              repeat' apply And.intro
              all_goals linarith
            · rcases le_total (a+b+p+5*e+4*j) (1999800) with c6|c6
              · iterate 8 right
                left; unfold sfiveW389 sfiveWindow
                repeat' apply And.intro
                all_goals linarith
              · iterate 4 right
                left; unfold sfiveW307 sfiveWindow
                repeat' apply And.intro
                all_goals linarith
      · rcases le_total (j+150) (a) with c3|c3
        · iterate 5 right
          left; unfold sfiveMark
          repeat' apply And.intro
          all_goals linarith
        · rcases le_total (p+150) (k+j) with c4|c4
          · iterate 6 right
            left; unfold sfiveW307 sfiveWindow
            repeat' apply And.intro
            all_goals linarith
          · rcases le_total (p+e+150) (j+c+d) with c5|c5
            · iterate 7 right
              left; unfold sfiveW307 sfiveWindow
              repeat' apply And.intro
              all_goals linarith
            · rcases le_total (2*k+2*c+2*d) (2*p+3*e+j) with c6|c6
              · iterate 8 right
                left; unfold sfiveW389 sfiveWindow
                repeat' apply And.intro
                all_goals linarith
              · iterate 9 right
                unfold sfiveW398 sfiveWindow
                repeat' apply And.intro
                all_goals linarith

set_option maxRecDepth 12000 in
set_option maxHeartbeats 100000000 in
theorem sfive_branch_3 (a b c d k p e q j : ℝ)
    (h : sfiveBase a b c d k p e q j)
    (hshort : 1000000+4*p+e ≤ 21*a+300)
    (hp : 3*a ≤ p) (hj : a ≤ j+500)
    (hmid : 502000 ≤ a+b+c) :
    sfiveShortB (a+e) (a+b+c-p) q ∨
    sfiveMark b (b+c+d-q) q ∨
    sfiveMark a (a-j) q ∨
    sfiveW307 (a+b) (a+b) j q ∨
    sfiveW389 (a+b) (a+b) (j+e) q ∨
    sfiveW307 (c+d) (c+d) j q := by
  unfold sfiveBase at h
  rcases h with ⟨h0,h1,h2,h3,h4,h5,h6,h7,h8,h9,h10,h11,h12,h13,h14,h15,h16,h17,h18,h19⟩
  rcases le_total (e+2000200) (a+3*k+p+3*d) with c0|c0
  · left; unfold sfiveShortB
    repeat' apply And.intro
    all_goals linarith
  · rcases le_total (p+e+150) (b+c+d) with c1|c1
    · right; left; unfold sfiveMark
      repeat' apply And.intro
      all_goals linarith
    · rcases le_total (j+150) (a) with c2|c2
      · iterate 2 right
        left; unfold sfiveMark
        repeat' apply And.intro
        all_goals linarith
      · rcases le_total (p+e+150) (a+b+j) with c3|c3
        · iterate 3 right
          left; unfold sfiveW307 sfiveWindow
          repeat' apply And.intro
          all_goals linarith
        · rcases le_total (a+b+p+5*e+4*j) (1999800) with c4|c4
          · rcases le_total (31*e+31*j) (8498300) with c5|c5
            · iterate 4 right
              left; unfold sfiveW389 sfiveWindow
              repeat' apply And.intro
              all_goals linarith
            · iterate 5 right
              unfold sfiveW307 sfiveWindow
              repeat' apply And.intro
              all_goals linarith
          · iterate 5 right
            unfold sfiveW307 sfiveWindow
            repeat' apply And.intro
            all_goals linarith

set_option maxRecDepth 12000 in
set_option maxHeartbeats 100000000 in
theorem sfive_branch_4 (a b c d k p e q j : ℝ)
    (h : sfiveBase a b c d k p e q j)
    (hlow : a ≤ 142840) (hshort : 4*p+e ≤ 14*a+200) :
    sfiveShortB (c+e) (a+c+d-p) q ∨
    sfiveShortA (b+e) (b+k-p) q := by
  unfold sfiveBase at h
  rcases h with ⟨h0,h1,h2,h3,h4,h5,h6,h7,h8,h9,h10,h11,h12,h13,h14,h15,h16,h17,h18,h19⟩
  rcases le_total (p+150) (a+c+d) with c0|c0
  · left; unfold sfiveShortB
    repeat' apply And.intro
    all_goals linarith
  · right; unfold sfiveShortA
    repeat' apply And.intro
    all_goals linarith

theorem sfive_middle (a b c d k p e q : ℝ) (ha : 139380 ≤ a)
    (hb : a ≤ b) (hc : b ≤ c) (hd : c ≤ d) (hk : 274750 ≤ k)
    (hs : a+b+c+d+k = 1000000) (hq : q = p+e)
    (hu : q ≤ 562500) (he : e ≤ 62500)
    (hh : 1000000+4*p+e ≤ 21*a+300 ∨ (a ≤ 142840 ∧ 4*p+e ≤ 14*a+200)) :
    a ≤ 181313 ∧ b+c+d ≤ 585870 ∧ b ≤ 195290 ∧ c+d+q ≤ 996200 := by
  rcases hh with h|⟨h,g⟩ <;> (repeat' apply And.intro) <;> linarith

theorem sfive_pair (a b c d k q : ℝ) (ha : 139380 ≤ a)
    (hb : a ≤ b) (hc : b ≤ c) (hd : d ≤ 277400) (hk : k ≤ 354600)
    (hs : a+b+c+d+k = 1000000) (hq : 529000 ≤ q)
    (hu : q+200 ≤ d+k) : sfiveMark d (d+k-q) q := by
  unfold sfiveMark
  repeat' apply And.intro
  all_goals linarith

theorem sfive_cut (a b c d k : ℝ) (ha : 139380 ≤ a)
    (hb : a ≤ b) (hs : a+b+c+d+k = 1000000) (h : 374600 ≤ c+d) :
    k ≤ 346640 := by
  linarith

theorem sfive_no_parent (a b c d k x w : ℝ)
    (hs : sfiveSmall a b c d k) (hx : a ≤ x) (hu : x ≤ c)
    (hw : k ≤ w) (hp : w = k ∨ x+w ≤ b+c+d)
    (hm : x+w ≤ 488000 ∨ 512000 ≤ x+w) : False := by
  unfold sfiveSmall at hs
  rcases hs with ⟨h₁,h₂,h₃⟩
  rcases hp with h|h <;> rcases hm with g|g <;> linarith

#print axioms sfive_middle
#print axioms sfive_pair
#print axioms sfive_cut
#print axioms sfive_no_parent

#print axioms sfive_branch_0
#print axioms sfive_branch_1
#print axioms sfive_branch_2
#print axioms sfive_branch_3
#print axioms sfive_branch_4

end GoldbachCollab.MajorBridge
end
