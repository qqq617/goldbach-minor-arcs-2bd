import Mathlib.Algebra.Field.ZMod
import Mathlib.Data.Int.Interval
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

open Finset

namespace GoldbachCollab.FejerSlotCounting

/-- Cardinality is counted in (a,s), since α≠0 determines a' from
β*a-α*a'=t*s. The variable s is any integer, not necessarily prime. -/
def slot (alpha beta t H L U : ℤ) : Finset (ℤ × ℤ) :=
  (((Icc (-H) H).erase 0) ×ˢ Icc L U).filter
    (fun p => alpha ∣ beta*p.1 - t*p.2)

theorem slot_a_dvd (alpha beta t a s : ℤ) (hcop : alpha.gcd beta = 1)
    (h : alpha ∣ beta*a-t*s) : (alpha.gcd t : ℤ) ∣ a := by
  obtain ⟨A,hA⟩ := Int.gcd_dvd_left alpha t
  obtain ⟨T,hT⟩ := Int.gcd_dvd_right alpha t
  obtain ⟨K,hK⟩ := h
  have hbez := Int.gcd_eq_gcd_ab alpha beta
  rw [hcop, Int.natCast_one] at hbez
  have hk : beta*a = (alpha.gcd t : ℤ)*(A*K+T*s) := by
    linear_combination hK + K*hA + s*hT
  refine ⟨A*(alpha.gcdA beta)*a+(A*K+T*s)*(alpha.gcdB beta),?_⟩
  calc
    a = (alpha*alpha.gcdA beta + beta*alpha.gcdB beta)*a := by rw [← hbez,one_mul]
    _ = (alpha*a)*alpha.gcdA beta+(beta*a)*alpha.gcdB beta := by ring
    _ = _ := by linear_combination (a*alpha.gcdA beta)*hA + alpha.gcdB beta*hk

/-- In each a-row, s lies in one residue class modulo α/gcd(α,t). -/
theorem slot_s_modEq (alpha beta t a s s' : ℤ) (halpha : 0 < alpha)
    (h : alpha ∣ beta*a - t*s) (h' : alpha ∣ beta*a - t*s') :
    s ≡ s' [ZMOD alpha / (alpha.gcd t : ℤ)] := by
  apply Int.ModEq.cancel_right_div_gcd halpha
  apply Int.modEq_iff_dvd.mpr
  have hp := Int.dvd_sub h h'
  convert hp using 1; ring

private theorem div_mono {x y k : ℤ} (hk : 0 < k) (hxy : x ≤ y) : x/k ≤ y/k :=
  (Int.le_ediv_iff_mul_le hk).2 ((Int.ediv_mul_le x hk.ne').trans hxy)

/-- Exact finite rectangle count by injection into quotient labels.
For H≥0, d=gcd(α,t)>0 and D=α/d, this is
  2 floor(H/d) (floor(U/D)-floor(L/D)+1). -/
theorem slot_card (alpha beta t H L U : ℤ) (halpha : 0 < alpha)
    (hH : 0 ≤ H) (hcop : alpha.gcd beta = 1) :
    let d := (alpha.gcd t : ℤ)
    let D := alpha / d
    (slot alpha beta t H L U).card ≤ (2*(H/d)).toNat * (U/D+1-L/D).toNat := by
  dsimp only
  let d := (alpha.gcd t : ℤ)
  let D := alpha/d
  have hd : 0 < d := by
    change (0:ℤ) < (alpha.gcd t : ℤ)
    exact_mod_cast Int.gcd_pos_of_ne_zero_left t halpha.ne'
  have hD : 0 < D :=
    Int.ediv_pos_of_pos_of_dvd halpha hd.le (Int.gcd_dvd_left alpha t)
  let target := ((Icc (-(H/d)) (H/d)).erase 0) ×ˢ Icc (L/D) (U/D)
  have hcount : (slot alpha beta t H L U).card ≤ target.card := by
    apply card_le_card_of_injOn (fun p : ℤ×ℤ => (p.1/d, p.2/D))
    · intro p hp
      simp only [SetLike.mem_coe,slot,mem_filter,mem_product,mem_erase,mem_Icc] at hp
      obtain ⟨⟨⟨ha0,haL,haU⟩,hsL,hsU⟩,he⟩ := hp
      have ha := Int.ediv_mul_cancel (slot_a_dvd alpha beta t p.1 p.2 hcop he)
      have haQ : p.1/d ≠ 0 := by
        intro hz
        apply ha0
        rw [hz,zero_mul] at ha
        exact ha.symm
      have haQL : -(H/d) ≤ p.1/d := by
        have hm : -(p.1/d) ≤ H/d := by
          apply (Int.le_ediv_iff_mul_le hd).2
          rw [neg_mul,ha]
          omega
        omega
      simpa only [target,SetLike.mem_coe,mem_product,mem_erase,mem_Icc] using
        And.intro (And.intro haQ ⟨haQL, div_mono hd haU⟩)
          ⟨div_mono hD hsL, div_mono hD hsU⟩
    · intro p hp q hq hpq
      simp only [SetLike.mem_coe,slot,mem_filter,mem_product,mem_erase,mem_Icc] at hp hq
      have hpa := Int.ediv_mul_cancel (slot_a_dvd alpha beta t p.1 p.2 hcop hp.2)
      have hqa := Int.ediv_mul_cancel (slot_a_dvd alpha beta t q.1 q.2 hcop hq.2)
      have hpaQ : p.1/d=q.1/d := congrArg Prod.fst hpq
      have hma : p.1=q.1 := hpa.symm.trans
        ((congrArg (fun x : ℤ => x*d) hpaQ).trans hqa)
      have hps : p.2 / D = q.2 / D := congrArg Prod.snd hpq
      have hmod : p.2 ≡ q.2 [ZMOD D] :=
        slot_s_modEq alpha beta t p.1 p.2 q.2 halpha hp.2 (by simpa only [hma] using hq.2)
      exact Prod.ext hma (Int.ext_ediv_modEq hps hmod)
  have hHD := Int.ediv_nonneg hH hd.le
  have htarget : target.card = (2*(H/d)).toNat * (U/D+1-L/D).toNat := by
    dsimp only [target]
    rw [card_product,card_erase_of_mem (mem_Icc.mpr ⟨by omega,hHD⟩),Int.card_Icc,Int.card_Icc]
    congr 1
    omega
  rw [htarget] at hcount
  exact hcount

/-- Uniform upper bound for a single prescribed nonzero or zero slot
quotient when the s interval has length at most G α. Thus for
α of scale S/g and s of scale S one may use G of scale g. -/
theorem slot_card_uniform (alpha beta t H L U G : ℤ) (halpha : 0 < alpha)
    (hH : 0 ≤ H) (hcop : alpha.gcd beta = 1) (hG : 1 ≤ G) (hwidth : U-L ≤ G*alpha) :
    (slot alpha beta t H L U).card ≤ (4*G*H).toNat := by
  let d := (alpha.gcd t : ℤ)
  let D := alpha/d
  have hd : 0 < d := by
    change (0:ℤ) < (alpha.gcd t : ℤ)
    exact_mod_cast Int.gcd_pos_of_ne_zero_left t halpha.ne'
  have hDa : D*d=alpha := Int.ediv_mul_cancel (Int.gcd_dvd_left alpha t)
  have hD : 0 < D :=
    Int.ediv_pos_of_pos_of_dvd halpha hd.le (Int.gcd_dvd_left alpha t)
  have hqL : L < (L/D)*D+D := (Int.ediv_le_iff_le_mul hD).1 le_rfl
  have hqU : U/D ≤ L/D+G*d := by
    apply (Int.ediv_le_iff_le_mul hD).2
    rw [add_mul,mul_assoc G,mul_comm d D,hDa]
    omega
  have Hq := Int.ediv_nonneg hH hd.le
  have hH1 : (H/d)*d ≤ H := Int.ediv_mul_le H hd.ne'
  have hH2 : H/d ≤ H := by
    have hm := mul_le_mul_of_nonneg_left (show 1 ≤ d by omega) Hq
    rw [mul_one] at hm
    exact hm.trans hH1
  have hGN : 0 ≤ G := by omega
  have hGD : 0 ≤ G*d := mul_nonneg hGN hd.le
  have hprod : 2*(H/d)*(G*d+1) ≤ 4*G*H := by
    calc
      _ = (2*G)*((H/d)*d)+2*(H/d) := by ring
      _ ≤ (2*G)*H+2*H := add_le_add
        (mul_le_mul_of_nonneg_left hH1 (by omega))
        (mul_le_mul_of_nonneg_left hH2 (by decide))
      _ ≤ _ := by
        have gh := mul_le_mul_of_nonneg_right hG hH
        rw [one_mul] at gh
        calc
          _ ≤ (2*G)*H+2*(G*H) :=
            add_le_add le_rfl (mul_le_mul_of_nonneg_left gh (show (0:ℤ) ≤ 2 by decide))
          _ = _ := by ring
  calc
    _ ≤ (2*(H/d)).toNat*(U/D+1-L/D).toNat :=
      slot_card alpha beta t H L U halpha hH hcop
    _ ≤ (2*(H/d)).toNat*(G*d+1).toNat :=
      Nat.mul_le_mul_left _ (Int.toNat_le_toNat (by omega))
    _ ≤ _ := by
      rw [← Int.toNat_mul (show 0 ≤ 2*(H/d) by omega) (show 0 ≤ G*d+1 by omega)]
      exact Int.toNat_le_toNat hprod

#print axioms slot_a_dvd
#print axioms slot_s_modEq
#print axioms slot_card
#print axioms slot_card_uniform

end GoldbachCollab.FejerSlotCounting
