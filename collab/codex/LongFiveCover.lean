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
def lfMark (s f q : ℝ) : Prop :=
  150 ≤ f ∧ 3*f+2*q-s ≤ 999800 ∧ 4*q+5*f+2*s ≤ 2999200 ∧
  201*s ≤ 134*(999800-q-f) ∧
  201*s+10*s-27*(2*q+f-1000000) ≤ 134*(999800-q-f) ∧
  201*s+20*s-67*(2*q+f-1000000) ≤ 134*(999800-q-f)

def lfWindow (n b t q : ℝ) : Prop :=
  n+q ≤ 999800 ∧ q+150 ≤ b+t ∧ 2*b+t ≤ 999800 ∧ 2*b+2*t+q ≤ 1999800

def lfW398 (n b t q : ℝ) : Prop :=
  lfWindow n b t q ∧ b+q ≤ 995000 ∧ t ≤ 250000

def lfW307 (n b t q : ℝ) : Prop :=
  lfWindow n b t q ∧
  7000000 ≤ 96*(1999800-b-q-4*t) ∧ 21000000 ≤ 96*(3*(1999800-b-q)-8*t-1000000)

def lfW389 (n b t q : ℝ) : Prop :=
  lfWindow n b t q ∧ 2000000 ≤ t+2*b+2*q ∧ 2*t ≤ 3*(q-b) ∧
  4*t+b+q ≤ 1999800 ∧ 2*t+b+q ≤ 1499800 ∧
  62*t ≤ 17*999800 ∧ 28*t ≤ 17*499800


def lfReach (b d p e j : ℝ) : Prop :=
  d ≤ 300000 ∧ 4*d+e+2*p ≤ b+1999500 ∧ 2*d+e+2*p ≤ b+1499500 ∧
  j+e+800 ≤ d ∧ 3*d+e+j ≤ 999200 ∧ d+e+j ≤ 499200 ∧ 3*(j+600) ≤ p

def lfDilate (s f q u v : ℝ) : Prop :=
  let t := u*f
  let h := 2*q+f-1000000
  100*v ≤ t ∧ 2*t ≤ v*(f-100) ∧ f ≤ 133500 ∧ 3*t ≤ v*133500 ∧
  3*t ≤ v*(1999700-3*q-3*f) ∧ 8*t ≤ v*(s-100) ∧
  4*t ≤ v*(h-100) ∧ 25*t ≤ v*(25*h-7*s-2500) ∧
  23*t ≤ v*(9*(s-h)-1600) ∧ 6*t ≤ v*(8*q-4000000-s-400) ∧
  v*(2*f+h-s+100) ≤ t ∧ t ≤ v*(q-2*h-100) ∧
  v*(5*f+8*h-4*q+1000000-2*s+400) ≤ t ∧
  3*s ≤ 2*(999900-q-f) ∧ v*(4*q+5*f+2*s-2999600) ≤ t

def lfRegion (a c d k p e : ℝ) : Prop :=
  145000 ≤ a ∧ c ≤ 155000 ∧ 286200 ≤ k ∧ k ≤ 301500 ∧
  253800 ≤ d ∧ d ≤ 271100 ∧ 403000 ≤ a+d ∧ c+d ≤ 416900 ∧
  493200 ≤ p ∧ 55400 ≤ e

def lfBase (a b c d k p e q j : ℝ) : Prop :=
  a+b+c+d+k = 1000000 ∧ 139380 ≤ a ∧ a ≤ b ∧ b ≤ c ∧ c ≤ d ∧
  d ≤ k ∧ 274750 ≤ k ∧ k ≤ 346640 ∧ 374600 ≤ c+d ∧
  c+d ≤ q-138880 ∧ k+d ≤ q+200 ∧ b+c+d ≤ q+200 ∧ d ≤ 277400 ∧
  q = p+e ∧ 529000 ≤ q ∧ q ≤ 562500 ∧ p ≤ 500000 ∧ e ≤ 62500 ∧
  466500 ≤ p ∧ 2*j ≤ p

set_option maxRecDepth 12000 in
set_option maxHeartbeats 100000000 in
theorem lf_branch_0 (a b c d k p e q j : ℝ)
    (h : lfBase a b c d k p e q j)
    (hshort : 1000000+4*p+e ≤ 21*a+300)
    (hp : p ≤ 3*b) (hj : p ≤ 3*j+1500)
    (hmid : 502000 ≤ d+k) :
    lfMark b (b+c+d-q) q ∨
    lfMark d (k+d-p) q ∨
    lfMark d (a+b+d-p) q ∨
    lfW307 (a+d) (a+d) j q ∨
    lfW307 (a+d) (a+d) (j+e) q := by
  unfold lfBase at h
  rcases h with ⟨h0,h1,h2,h3,h4,h5,h6,h7,h8,h9,h10,h11,h12,h13,h14,h15,h16,h17,h18,h19⟩
  rcases le_total (p+e+150) (b+c+d) with c0|c0
  · left; unfold lfMark
    repeat' apply And.intro
    all_goals linarith
  · rcases le_total (3*k+2*e+2*d) (p+999800) with c1|c1
    · right; left; unfold lfMark
      repeat' apply And.intro
      all_goals linarith
    · rcases le_total (2*e+2000200) (3*k+p+3*c+d) with c2|c2
      · iterate 2 right
        left; unfold lfMark
        repeat' apply And.intro
        all_goals linarith
      · rcases le_total (p+e+150) (a+j+d) with c3|c3
        · iterate 3 right
          left; unfold lfW307 lfWindow
          repeat' apply And.intro
          all_goals linarith
        · iterate 4 right
          unfold lfW307 lfWindow
          repeat' apply And.intro
          all_goals linarith

set_option maxRecDepth 12000 in
set_option maxHeartbeats 100000000 in
theorem lf_branch_1 (a b c d k p e q j : ℝ)
    (h : lfBase a b c d k p e q j)
    (hshort : 1000000+4*p+e ≤ 21*a+300)
    (hp : 3*b ≤ p) (hj : b ≤ j+500)
    (hmid : 502000 ≤ d+k) :
    lfMark b (b+c+d-q) q ∨
    lfMark b (b-j) q ∨
    lfW307 (b+c) (b+c) j q ∨
    lfW398 k (k+e) j q ∨
    lfW398 (c+d) (c+d) j q ∨
    lfW398 (c+d) (c+d) (j+e) q ∨
    lfMark d (k+d-p) q ∨
    lfW398 (a+d) (a+d) (j+e) q ∨
    lfW389 (a+d) (a+d) (j+e) q ∨
    lfMark d (k+d-q) q ∨
    lfW307 (b+c) (b+c+e) j q ∨
    lfW307 (c+d) (c+d) j q ∨
    lfW307 (a+d) (a+d) j q ∨
    lfMark d (a+d-q+j) q ∨
    lfDilate d (d+k-p) q 1 3 ∨
    lfDilate d (a+b+d-p) q 1 3 ∨
    lfReach b d p e j ∨
    lfDilate d (a+b+d-p) q 47 100 ∨
    lfDilate d (d+k-p) q 47 100 ∨
    lfMark d (d-j-e) q ∨
    lfRegion a c d k p e := by
  unfold lfBase at h
  rcases h with ⟨h0,h1,h2,h3,h4,h5,h6,h7,h8,h9,h10,h11,h12,h13,h14,h15,h16,h17,h18,h19⟩
  rcases le_total (p+e+150) (b+c+d) with c0|c0
  · left; unfold lfMark
    repeat' apply And.intro
    all_goals linarith
  · rcases le_total (j+150) (b) with c1|c1
    · right; left; unfold lfMark
      repeat' apply And.intro
      all_goals linarith
    · rcases le_total (p+e+150) (b+j+c) with c2|c2
      · iterate 2 right
        left; unfold lfW307 lfWindow
        repeat' apply And.intro
        all_goals linarith
      · rcases le_total (p+150) (k+j) with c3|c3
        · rcases le_total (2*k+2*e+j) (999800) with c4|c4
          · iterate 3 right
            left; unfold lfW398 lfWindow
            repeat' apply And.intro
            all_goals linarith
          · rcases le_total (p+300) (a+b+d) with c5|c5
            · iterate 15 right
              left; simp only [lfDilate]
              repeat' apply And.intro
              all_goals linarith
            · rcases le_total (j+2*c+2*d) (999800) with c6|c6
              · iterate 4 right
                left; unfold lfW398 lfWindow
                repeat' apply And.intro
                all_goals linarith
              · iterate 12 right
                left; unfold lfW307 lfWindow
                repeat' apply And.intro
                all_goals linarith
        · rcases le_total (e+j+2*c+2*d) (999800) with c4|c4
          · rcases le_total (e+j) (250000) with c5|c5
            · iterate 5 right
              left; unfold lfW398 lfWindow
              repeat' apply And.intro
              all_goals linarith
            · iterate 8 right
              left; unfold lfW389 lfWindow
              repeat' apply And.intro
              all_goals linarith
          · rcases le_total (3*k+2*e+2*d) (p+999800) with c5|c5
            · iterate 6 right
              left; unfold lfMark
              repeat' apply And.intro
              all_goals linarith
            · rcases le_total (2*a+e+j+2*d) (999800) with c6|c6
              · rcases le_total (e+j) (250000) with c7|c7
                · iterate 7 right
                  left; unfold lfW398 lfWindow
                  repeat' apply And.intro
                  all_goals linarith
                · iterate 8 right
                  left; unfold lfW389 lfWindow
                  repeat' apply And.intro
                  all_goals linarith
              · rcases le_total (p+e+150) (k+d) with c7|c7
                · iterate 9 right
                  left; unfold lfMark
                  repeat' apply And.intro
                  all_goals linarith
                · rcases le_total (p+150) (b+j+c) with c8|c8
                  · iterate 10 right
                    left; unfold lfW307 lfWindow
                    repeat' apply And.intro
                    all_goals linarith
                  · rcases le_total (p+e+150) (j+c+d) with c9|c9
                    · rcases le_total (j+2*c+2*d) (999800) with c10|c10
                      · iterate 11 right
                        left; unfold lfW307 lfWindow
                        repeat' apply And.intro
                        all_goals linarith
                      · rcases le_total (2*a+j+2*d) (999800) with c11|c11
                        · rcases le_total (p+e+150) (a+j+d) with c12|c12
                          · iterate 12 right
                            left; unfold lfW307 lfWindow
                            repeat' apply And.intro
                            all_goals linarith
                          · iterate 19 right
                            left; unfold lfMark
                            repeat' apply And.intro
                            all_goals linarith
                        · rcases le_total (3*a+3*j+2*d) (p+e+999800) with c12|c12
                          · rcases le_total (5*a+5*j+7*d) (p+e+2999200) with c13|c13
                            · rcases le_total (2*a+2*j+5*d) (1999600) with c14|c14
                              · iterate 13 right
                                left; unfold lfMark
                                repeat' apply And.intro
                                all_goals linarith
                              · iterate 20 right
                                unfold lfRegion
                                repeat' apply And.intro
                                all_goals linarith
                            · iterate 20 right
                              unfold lfRegion
                              repeat' apply And.intro
                              all_goals linarith
                          · rcases le_total (8*k+6*e+5*d) (2*p+2999700) with c13|c13
                            · rcases le_total (7*k+6*e+10*d) (p+4499400) with c14|c14
                              · rcases le_total (2*k+2*e+5*d) (1999800) with c15|c15
                                · iterate 14 right
                                  left; simp only [lfDilate]
                                  repeat' apply And.intro
                                  all_goals linarith
                                · iterate 20 right
                                  unfold lfRegion
                                  repeat' apply And.intro
                                  all_goals linarith
                              · iterate 20 right
                                unfold lfRegion
                                repeat' apply And.intro
                                all_goals linarith
                            · rcases le_total (403000) (a+d) with c14|c14
                              · rcases le_total (55400) (e) with c15|c15
                                · rcases le_total (253800) (d) with c16|c16
                                  · iterate 20 right
                                    unfold lfRegion
                                    repeat' apply And.intro
                                    all_goals linarith
                                  · iterate 18 right
                                    left; simp only [lfDilate]
                                    repeat' apply And.intro
                                    all_goals linarith
                                · iterate 18 right
                                  left; simp only [lfDilate]
                                  repeat' apply And.intro
                                  all_goals linarith
                              · iterate 18 right
                                left; simp only [lfDilate]
                                repeat' apply And.intro
                                all_goals linarith
                    · rcases le_total (6*e+5000300) (8*k+2*p+8*c+3*d) with c10|c10
                      · rcases le_total (2*e+3*d+200) (2*k+2*c) with c11|c11
                        · rcases le_total (6*e+3*d+2500600) (7*k+p+7*c) with c12|c12
                          · iterate 15 right
                            left; simp only [lfDilate]
                            repeat' apply And.intro
                            all_goals linarith
                          · iterate 17 right
                            left; simp only [lfDilate]
                            repeat' apply And.intro
                            all_goals linarith
                        · iterate 16 right
                          left; unfold lfReach
                          repeat' apply And.intro
                          all_goals linarith
                      · rcases le_total (2*p+e+4*d) (b+1999500) with c11|c11
                        · rcases le_total (e+j+3*d) (999200) with c12|c12
                          · rcases le_total (3*j+1800) (p) with c13|c13
                            · iterate 16 right
                              left; unfold lfReach
                              repeat' apply And.intro
                              all_goals linarith
                            · rcases le_total (253*a+253*b+200*e+153*d) (53*p+99990000) with c14|c14
                              · iterate 17 right
                                left; simp only [lfDilate]
                                repeat' apply And.intro
                                all_goals linarith
                              · rcases le_total (253*k+200*e+153*d) (53*p+99990000) with c15|c15
                                · iterate 18 right
                                  left; simp only [lfDilate]
                                  repeat' apply And.intro
                                  all_goals linarith
                                · iterate 19 right
                                  left; unfold lfMark
                                  repeat' apply And.intro
                                  all_goals linarith
                          · rcases le_total (k) (301500) with c13|c13
                            · iterate 20 right
                              unfold lfRegion
                              repeat' apply And.intro
                              all_goals linarith
                            · iterate 19 right
                              left; unfold lfMark
                              repeat' apply And.intro
                              all_goals linarith
                        · iterate 20 right
                          unfold lfRegion
                          repeat' apply And.intro
                          all_goals linarith

set_option maxRecDepth 12000 in
set_option maxHeartbeats 100000000 in
theorem lf_branch_2 (a b c d k p e q j : ℝ)
    (h : lfBase a b c d k p e q j)
    (hshort : 1000000+4*p+e ≤ 21*a+300)
    (hp : p ≤ 3*b) (hj : p ≤ 3*j+1500)
    (hmid : 502000 ≤ a+b+c) :
    lfMark c (a+b+c-p) q ∨
    lfMark b (b+c+d-q) q ∨
    lfDilate c (a+b+c-p) q 1 3 ∨
    lfDilate c (a+b+c-p) q 47 100 ∨
    lfW307 (a+b) (a+b) j q ∨
    lfW307 (a+c) (a+c) j q ∨
    lfW389 (a+c) (a+c) (j+e) q ∨
    lfW398 (b+d) (b+d) j q := by
  unfold lfBase at h
  rcases h with ⟨h0,h1,h2,h3,h4,h5,h6,h7,h8,h9,h10,h11,h12,h13,h14,h15,h16,h17,h18,h19⟩
  rcases le_total (2*e+2000200) (3*k+p+c+3*d) with c0|c0
  · left; unfold lfMark
    repeat' apply And.intro
    all_goals linarith
  · rcases le_total (p+e+150) (b+c+d) with c1|c1
    · right; left; unfold lfMark
      repeat' apply And.intro
      all_goals linarith
    · rcases le_total (8*a+8*b+6*e+5*c) (2*p+2999700) with c2|c2
      · iterate 2 right
        left; simp only [lfDilate]
        repeat' apply And.intro
        all_goals linarith
      · rcases le_total (253*a+253*b+200*e+153*c) (53*p+99990000) with c3|c3
        · iterate 3 right
          left; simp only [lfDilate]
          repeat' apply And.intro
          all_goals linarith
        · rcases le_total (p+e+150) (a+b+j) with c4|c4
          · iterate 4 right
            left; unfold lfW307 lfWindow
            repeat' apply And.intro
            all_goals linarith
          · rcases le_total (p+e+150) (a+j+c) with c5|c5
            · iterate 5 right
              left; unfold lfW307 lfWindow
              repeat' apply And.intro
              all_goals linarith
            · rcases le_total (a+p+5*e+4*j+c) (1999800) with c6|c6
              · rcases le_total (31*e+31*j) (8498300) with c7|c7
                · iterate 6 right
                  left; unfold lfW389 lfWindow
                  repeat' apply And.intro
                  all_goals linarith
                · iterate 7 right
                  unfold lfW398 lfWindow
                  repeat' apply And.intro
                  all_goals linarith
              · iterate 7 right
                unfold lfW398 lfWindow
                repeat' apply And.intro
                all_goals linarith

set_option maxRecDepth 12000 in
set_option maxHeartbeats 100000000 in
theorem lf_branch_3 (a b c d k p e q j : ℝ)
    (h : lfBase a b c d k p e q j)
    (hshort : 1000000+4*p+e ≤ 21*a+300)
    (hp : 3*b ≤ p) (hj : b ≤ j+500)
    (hmid : 502000 ≤ a+b+c) :
    lfDilate c (a+b+c-p) q 1 3 ∨
    lfDilate c (a+b+c-p) q 47 100 ∨
    lfW307 (a+b) (a+b) j q ∨
    lfW307 (a+c) (a+c) j q ∨
    lfW389 (a+d) (a+d) (j+e) q := by
  unfold lfBase at h
  rcases h with ⟨h0,h1,h2,h3,h4,h5,h6,h7,h8,h9,h10,h11,h12,h13,h14,h15,h16,h17,h18,h19⟩
  rcases le_total (8*a+8*b+6*e+5*c) (2*p+2999700) with c0|c0
  · left; simp only [lfDilate]
    repeat' apply And.intro
    all_goals linarith
  · rcases le_total (253*a+253*b+200*e+153*c) (53*p+99990000) with c1|c1
    · right; left; simp only [lfDilate]
      repeat' apply And.intro
      all_goals linarith
    · rcases le_total (p+e+150) (a+b+j) with c2|c2
      · iterate 2 right
        left; unfold lfW307 lfWindow
        repeat' apply And.intro
        all_goals linarith
      · rcases le_total (p+e+150) (a+j+c) with c3|c3
        · iterate 3 right
          left; unfold lfW307 lfWindow
          repeat' apply And.intro
          all_goals linarith
        · iterate 4 right
          unfold lfW389 lfWindow
          repeat' apply And.intro
          all_goals linarith

set_option maxRecDepth 12000 in
set_option maxHeartbeats 100000000 in
theorem lf_branch_4 (a b c d k p e q j : ℝ)
    (h : lfBase a b c d k p e q j)
    (hlow : a ≤ 142840) (hshort : 4*p+e ≤ 14*a+200)
    (hp : p ≤ 3*b) (_hj : p ≤ 3*j+1500)
    (_hmid : 502000 ≤ d+k) :
    lfMark d (a+b+d-p) q ∨
    lfDilate d (a+b+d-p) q 1 3 := by
  unfold lfBase at h
  rcases h with ⟨h0,h1,h2,h3,h4,h5,h6,h7,h8,h9,h10,h11,h12,h13,h14,h15,h16,h17,h18,h19⟩
  rcases le_total (2*e+2000200) (3*k+p+3*c+d) with c0|c0
  · left; unfold lfMark
    repeat' apply And.intro
    all_goals linarith
  · right; simp only [lfDilate]
    repeat' apply And.intro
    all_goals linarith

set_option maxRecDepth 12000 in
set_option maxHeartbeats 100000000 in
theorem lf_branch_5 (a b c d k p e q j : ℝ)
    (h : lfBase a b c d k p e q j)
    (hlow : a ≤ 142840) (hshort : 4*p+e ≤ 14*a+200)
    (hp : 3*b ≤ p) (hj : b ≤ j+500)
    (hmid : 502000 ≤ d+k) :
    lfMark d (a+b+d-p) q ∨
    lfDilate d (a+b+d-p) q 1 3 ∨
    lfMark d (k+d-q) q ∨
    lfW307 (a+b) (a+b+e) j q ∨
    lfW307 k k (j+e) q ∨
    lfW389 (a+d) (a+d) (j+e) q ∨
    lfW307 (c+d) (c+d) (j+e) q ∨
    lfDilate c (c+k-p) q 47 100 ∨
    lfMark a (a+c-p+j) q := by
  unfold lfBase at h
  rcases h with ⟨h0,h1,h2,h3,h4,h5,h6,h7,h8,h9,h10,h11,h12,h13,h14,h15,h16,h17,h18,h19⟩
  rcases le_total (p+150) (a+b+d) with c0|c0
  · rcases le_total (2*e+2000200) (3*k+p+3*c+d) with c1|c1
    · left; unfold lfMark
      repeat' apply And.intro
      all_goals linarith
    · right; left; simp only [lfDilate]
      repeat' apply And.intro
      all_goals linarith
  · rcases le_total (p+e+150) (k+d) with c1|c1
    · iterate 2 right
      left; unfold lfMark
      repeat' apply And.intro
      all_goals linarith
    · rcases le_total (p+150) (a+b+j) with c2|c2
      · iterate 3 right
        left; unfold lfW307 lfWindow
        repeat' apply And.intro
        all_goals linarith
      · rcases le_total (p+150) (k+j) with c3|c3
        · rcases le_total (3*k+3*p+15*e+12*j) (5780650) with c4|c4
          · iterate 4 right
            left; unfold lfW307 lfWindow
            repeat' apply And.intro
            all_goals linarith
          · iterate 5 right
            left; unfold lfW389 lfWindow
            repeat' apply And.intro
            all_goals linarith
        · rcases le_total (e+j+2*c+2*d) (999800) with c4|c4
          · iterate 6 right
            left; unfold lfW307 lfWindow
            repeat' apply And.intro
            all_goals linarith
          · rcases le_total (141*k+191*c+200020000) (541*p+400*e) with c5|c5
            · iterate 7 right
              left; simp only [lfDilate]
              repeat' apply And.intro
              all_goals linarith
            · iterate 8 right
              unfold lfMark
              repeat' apply And.intro
              all_goals linarith

set_option maxRecDepth 12000 in
set_option maxHeartbeats 100000000 in
theorem lf_branch_6 (a b c d k p e q j : ℝ)
    (h : lfBase a b c d k p e q j)
    (hlow : a ≤ 142840) (hshort : 4*p+e ≤ 14*a+200)
    (_hp : p ≤ 3*b) (_hj : p ≤ 3*j+1500)
    (hmid : 502000 ≤ a+b+c) :
    lfMark c (a+b+c-p) q := by
  unfold lfBase at h
  rcases h with ⟨h0,h1,h2,h3,h4,h5,h6,h7,h8,h9,h10,h11,h12,h13,h14,h15,h16,h17,h18,h19⟩
  unfold lfMark
  repeat' apply And.intro
  all_goals linarith

set_option maxRecDepth 12000 in
set_option maxHeartbeats 100000000 in
theorem lf_branch_7 (a b c d k p e q j : ℝ)
    (h : lfBase a b c d k p e q j)
    (hlow : a ≤ 142840) (hshort : 4*p+e ≤ 14*a+200)
    (hp : 3*b ≤ p) (_hj : b ≤ j+500)
    (hmid : 502000 ≤ a+b+c) :
    False := by
  unfold lfBase at h
  rcases h with ⟨h0,h1,h2,h3,h4,h5,h6,h7,h8,h9,h10,h11,h12,h13,h14,h15,h16,h17,h18,h19⟩
  linarith

theorem lf_parent (a c d k p e x y r w : ℝ)
    (h : lfRegion a c d k p e) (hx : a ≤ x) (ho : x ≤ y) (hy : y ≤ c)
    (hr : a ≤ r) (hs : r ≤ c) (hw : w = r+d) :
    145000 ≤ x ∧ x ≤ y ∧ y ≤ 155000 ∧ 286200 ≤ k ∧ k ≤ 301500 ∧
    403000 ≤ w ∧ w ≤ 416900 ∧ 493200 ≤ p := by
  unfold lfRegion at h
  rcases h with ⟨h0,h1,h2,h3,h4,h5,h6,h7,h8,h9⟩
  repeat' apply And.intro
  all_goals linarith

theorem lf_no_reach (b d p e j T : ℝ) (hl : T ≤ j+500)
    (he : p ≤ 3*b → p ≤ 3*T)
    (hs : 3*b ≤ p → 4*d+e+2*p ≤ b+1999500 → 2*d+e+2*p ≤ b+1499500 →
      min (min (d-e-200) (999800-3*d-e)) (min (499800-d-e) (p/3)) ≤ T) :
    ¬lfReach b d p e j := by
  intro h
  unfold lfReach at h
  rcases h with ⟨h0,h1,h2,h3,h4,h5,h6⟩
  rcases le_total p (3*b) with h|h
  · linarith [he h]
  have hm : j+600 ≤ min (min (d-e-200) (999800-3*d-e)) (min (499800-d-e) (p/3)) := by
    apply le_min <;> apply le_min <;> linarith
  linarith [hs h h1 h2]

#print axioms lf_parent
#print axioms lf_no_reach
#print axioms lf_branch_0
#print axioms lf_branch_1
#print axioms lf_branch_2
#print axioms lf_branch_3
#print axioms lf_branch_4
#print axioms lf_branch_5
#print axioms lf_branch_6
#print axioms lf_branch_7

end GoldbachCollab.MajorBridge
end
