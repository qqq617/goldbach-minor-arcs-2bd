import ShortPrimeMiddlePair
import LowerHalfProducts

/-! Note 304. The exponents below the cut 21/40 and the five-prime correction. -/
namespace GoldbachCollab.MajorBridge

def AuxiliaryPair (n s q : ℝ) : Prop :=
  q+5/10000 ≤ n ∧ n ≤ 3/5 ∧ 2*n-s ≤ 1 ∧ q-s-1/10000 ≥ 1/5 ∧
  n-q-s ≤ -(39/100000) ∧ (n-q)+(n+q-1)/2-s ≤ -(19/100000) ∧
  n+q-1-s ≤ -(5/10000) ∧
  7/64-1+(n+q)/2+3*(s+1/10000)/2 ≤ -(1/100) ∧
  7/64-1/2+3*(s+1/10000)/2+(7/64)*(n+q-1+s+1/10000) ≤ -(6/1000)

theorem pair_auxiliary {n s q : ℝ}
    (hn : n ≤ 3/5) (hs : 167/1250 ≤ s) (hs' : s ≤ 23/100)
    (hq : 111/256 ≤ q) (hq' : q ≤ 21/40) (hd : 2*n-s ≤ 1)
    (hf : q+5/10000 ≤ n) (h : n+2*s ≤ 1 ∨ (n ≤ 5776/10000 ∧ s ≤ 219/1000)) :
    AuxiliaryPair n s q := by
  unfold AuxiliaryPair
  rcases h with h|⟨h,h'⟩ <;> repeat' first | apply And.intro | linarith

theorem outer_auxiliary {x y z w q : ℝ}
    (hx : 167/1250 ≤ x) (hx' : x ≤ 23/100) (hy : x ≤ y) (hz : y ≤ z)
    (hw : w ≤ y+z) (ht : x+y+z+w ≤ 1)
    (hq : 111/256 ≤ q) (hq' : q ≤ 21/40) (hf : q+5/10000 ≤ x+w) :
    AuxiliaryPair (x+w) x q := by
  apply pair_auxiliary (by linarith) hx hx' hq hq' (by linarith) hf
  exact Or.inl (by linarith)

theorem inner_auxiliary {x y z w q : ℝ} (hx : 167/1250 ≤ x) (hy : x ≤ y)
    (hy' : y ≤ 219/1000) (hw : z ≤ w) (ht : x+y+z+w ≤ 1)
    (hq : 111/256 ≤ q) (hq' : q ≤ 21/40) (hf : q+5/10000 ≤ y+z) :
    AuxiliaryPair (y+z) y q := by
  apply pair_auxiliary (by linarith) (by linarith) (by linarith) hq hq' (by linarith) hf
  exact Or.inr ⟨by linarith,hy'⟩

theorem outer_auxiliary_large {x y z w q : ℝ} (hx : 23/100 ≤ x)
    (hy : x ≤ y) (hz : y ≤ z) (hw : z ≤ w) (ht : x+y+z+w ≤ 1)
    (hq : 111/256 ≤ q) :
    3*(x+w)/2-1 ≤ -(19/100) ∧ 3*(x+w)-q-1-x < -(3/100) ∧
    x+w+3*x/2-1+7/128+max 0 (1/4-x)/2 < -(3/100) := by
  have h : max 0 (1/4-x) ≤ 1/4-x := max_le (by linarith) (by linarith)
  repeat' first | apply And.intro | linarith

theorem outer_pair_envelope {n m b e : ℝ} (ht : 99999/100000 ≤ n+m)
    (hb : m ≤ b+1/100000) (hq : b+e ≤ 21/40) (hu : n ≤ b+e+5/10000) :
    n ≤ 5255/10000 ∧ 1-n-2/100000 ≤ b ∧ e ≤ n-47498/100000 ∧
    e ≤ 5052/100000 := by
  repeat' first | apply And.intro | linarith

def UpperSixth (n b e t : ℝ) : Prop :=
  3*(n+e)/2-1 ≤ -(13/100) ∧
  3*n-b+2*e-1-t ≤ -(46/100000) ∧
  n+e+3*t/2-1+7/192+2*max 0 (1/4-t)/3 ≤ -(7/100000)

theorem outer_pair_moderate {n b e s : ℝ}
    (hn : n ≤ 5255/10000) (hb : 1-n-2/100000 ≤ b) (he : e ≤ n-47498/100000)
    (hs : 167/1250 ≤ s) (hs' : s ≤ 2583/10000)
    (h : 153/1000 ≤ s ∨ n ≤ 521/1000) :
    UpperSixth n b e (if s ≤ 206/1000 then s+e else s) := by
  have ht : ∀ t : ℝ, t ≤ 2583/10000 →
      n+e+3*t/2-1+7/192+2*max 0 (1/4-t)/3 ≤ -(7/100000) := by
    intro t ht'
    have h₁ : max 0 (1/4-t) ≤ 2583/10000-t := max_le (by linarith) (by linarith)
    linarith
  unfold UpperSixth
  split
  · exact ⟨by linarith, by rcases h with h|h <;> linarith, ht _ (by linarith)⟩
  · exact ⟨by linarith, by linarith, ht _ hs'⟩

theorem middle_loss_uniform {s h : ℝ} (hs : 0 ≤ s) (hh : 0 ≤ h) :
    MiddleLoss s h ≤ 4*s/67 := by
  rcases le_total h (12*s/67) with h'|h'
  · linarith [middle_loss_direct (s:=s) hh]
  exact le_trans (middle_loss_alternative s h)
    (max_le (by linarith) (max_le (by linarith) (by linarith)))

theorem outer_pair_wide {n b e s : ℝ} (hn : n ≤ 5255/10000)
    (hb : 1-n-2/100000 ≤ b) (hb' : b ≤ 1/2)
    (he : e ≤ 5052/100000) (hq : b+e ≤ 21/40)
    (hs : 2583/10000 ≤ s) (hs' : 2*s ≤ n) (hh : 0 ≤ n+(b+e)+e-1) :
    n+e ≤ 57602/100000 ∧ 166/10000 ≤ n-b ∧ n-b ≤ 5102/100000 ∧
    n+(b+e)+e-1 ≤ 10102/100000 ∧
    2*(n-b)+n+(b+e)+e-1-s ≤ -(5524/100000) ∧
    MiddleSpec n s (b+e) e ≤ -(14/1000) := by
  have hm : max 0 (1/4+(n-(b+e)+e)/4-s) ≤ 262755/1000000-s :=
    max_le (by linarith) (by linarith)
  have h := middle_loss_uniform (s:=s) (by linarith) hh
  unfold MiddleSpec
  repeat' first | apply And.intro | linarith

theorem outer_pair_short {x y z w : ℝ} (hx : 167/1250 ≤ x) (hw : z ≤ w)
    (ht : x+y+z+w ≤ 1) (hn : 521/1000 ≤ y+z) :
    1756/10000 ≤ y := by linarith

theorem outer_pair_long {x w : ℝ} (hx : 167/1250 ≤ x) (hx' : x ≤ 153/1000)
    (hn : 521/1000 ≤ x+w) (hn' : x+w ≤ 5255/10000) :
    368/1000 ≤ w ∧ w ≤ 3919/10000 ∧ w < 3*(167/1250) ∧
    21/1000 ≤ w-(1/2-x) ∧ 15125/1000000 ≤ w-(2*x+3/64) := by
  repeat' first | apply And.intro | linarith

def CorrectiveTriple (n m s : ℝ) : Prop :=
  m ≤ 4995/10000 ∧ 50049/100000 ≤ n ∧ 2*n-s ≤ 1 ∧ n ≤ 3/5 ∧ s ≤ 1/5 ∧ 3*s ≤ n

theorem corrective_pair {a b c d e : ℝ}
    (ha : 167/1250 ≤ a) (hab : a ≤ b) (hbc : b ≤ c) (hcd : c ≤ d) (hde : d ≤ e)
    (ht : 99999/100000 ≤ a+b+c+d+e) (ht' : a+b+c+d+e ≤ 1)
    (hj : a+e ≤ 479/1000) :
    (b+e ≤ 4995/10000 ∧ c+d ≤ b+e ∧ CorrectiveTriple (a+c+d) (b+e) a) ∨
    (b+e ≤ 4995/10000 ∧ b+e ≤ c+d ∧ CorrectiveTriple (a+b+e) (c+d) a) ∨
    (4995/10000 ≤ b+e ∧ CorrectiveTriple (b+c+d) (a+e) b) := by
  unfold CorrectiveTriple
  rcases le_total (b+e) (4995/10000) with h|h
  · rcases le_total (c+d) (b+e) with h₁|h₁
    · left
      repeat' first | apply And.intro | linarith
    · right; left
      repeat' first | apply And.intro | linarith
  · right; right
    repeat' first | apply And.intro | linarith

theorem corrective_upper {n m s q : ℝ} (hc : CorrectiveTriple n m s) (hs : 167/1250 ≤ s)
    (hq : 111/256 ≤ q) (hq' : q ≤ 21/40) (hf : q+5/10000 ≤ n) :
    AuxiliaryPair n s q := by
  obtain ⟨_,_,h,hn,h',_⟩ := hc
  apply pair_auxiliary hn hs (by linarith) hq hq' h hf
  left
  linarith

end GoldbachCollab.MajorBridge
