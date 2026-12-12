import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Finset.Sort
import Mathlib.Order.Interval.Finset.Nat
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.GCongr

/-!
Finite Gram, moving window, and vector bounds in 005, 009, 011 and 012.
The sample need only be ordered. It need not consist of consecutive even integers.
-/
open Finset

noncomputable section
namespace GoldbachCollab.ShiftGram

variable {ι α : Type*}

/-- The real dot product on the finite parent interval. -/
def pair (s : Finset α) (v w : α → ℝ) := ∑ n ∈ s, v n * w n

def mass (s : Finset α) (v : α → ℝ) := ∑ n ∈ s, (v n)^2

theorem mass_nonneg (s : Finset α) (v : α → ℝ) : 0 ≤ mass s v :=
  sum_nonneg (fun _ _ => sq_nonneg _)

theorem pair_swap (s : Finset α) (v w : α → ℝ) : pair s v w = pair s w v := by
  unfold pair
  exact sum_congr rfl fun i _ => mul_comm _ _

theorem pair_sub (s : Finset α) (v w z : α → ℝ) :
    pair s (v - w) z = pair s v z - pair s w z := by
  simp only [pair, Pi.sub_apply, sub_mul, sum_sub_distrib]

theorem pair_sq (s : Finset α) (v w : α → ℝ) :
    (pair s v w)^2 ≤ mass s v * mass s w :=
  sum_mul_sq_le_sq_mul_sq s v w

/-- A diagonal and a uniform estimate for distinct indices suffice. -/
theorem row_bound (s : Finset α) (E : Finset ι) (g : ι → α → ℝ)
    {P Q : ℝ} (hQ : 0 ≤ Q)
    (diag : ∀ i ∈ E, mass s (g i) ≤ P)
    (cross : ∀ i ∈ E, ∀ j ∈ E, i ≠ j → |pair s (g i) (g j)| ≤ Q) :
    ∀ i ∈ E, ∑ j ∈ E, |pair s (g i) (g j)| ≤ P + E.card * Q := by
  classical
  intro i hi
  calc
    _ ≤ ∑ j ∈ E, ((if i = j then P else 0) + Q) := by
      refine sum_le_sum ?_
      intro j hj
      by_cases h : i = j
      · subst j
        rw [ite_eq_left rfl, show pair s (g i) (g i) = mass s (g i) by
          simp only [pair, mass, sq], abs_of_nonneg (mass_nonneg s _)]
        exact (diag i hi).trans (le_add_of_nonneg_right hQ)
      · rw [ite_eq_right h, zero_add]
        exact cross i hi j hj h
    _ = _ := by simp [sum_add_distrib, hi]

theorem gram_expand (s : Finset α) (E : Finset ι) (g : ι → α → ℝ) (c : ι → ℝ) :
    mass s (fun n => ∑ i ∈ E, c i * g i n) =
     ∑ i ∈ E, ∑ j ∈ E, (c i * c j) * pair s (g i) (g j) := by
  unfold mass pair
  simp only [sq, sum_mul, mul_sum]
  rw [sum_comm]
  refine sum_congr rfl ?_
  intro i _
  rw [sum_comm]
  exact sum_congr rfl fun j _ => sum_congr rfl fun n _ => by ring

theorem cross_square (x y z : ℝ) :
    2 * (x * y * z) ≤ x^2 * |z| + y^2 * |z| := by
  calc
    _ ≤ 2 * |x * y * z| := by gcongr; exact le_abs_self _
    _ = 2 * (|x| * |y|) * |z| := by rw [abs_mul, abs_mul]; ring
    _ ≤ (x^2 + y^2) * |z| := by
      refine mul_le_mul_of_nonneg_right ?_ (abs_nonneg _)
      nlinarith [sq_nonneg (|x| - |y|), sq_abs x, sq_abs y]
    _ = _ := by ring

theorem gram_energy (s : Finset α) (E : Finset ι) (g : ι → α → ℝ)
    {R : ℝ} (h : ∀ i ∈ E, ∑ j ∈ E, |pair s (g i) (g j)| ≤ R) (c : ι → ℝ) :
    mass s (fun n => ∑ i ∈ E, c i * g i n) ≤ R * ∑ i ∈ E, (c i)^2 := by
  have hrow : ∑ i ∈ E, ∑ j ∈ E, (c i)^2 * |pair s (g i) (g j)| ≤
      R * ∑ i ∈ E, (c i)^2 := by
    rw [mul_sum]
    refine sum_le_sum ?_
    intro i hi
    rw [← mul_sum, mul_comm R]
    exact mul_le_mul_of_nonneg_left (h i hi) (sq_nonneg _)
  have hcol : ∑ i ∈ E, ∑ j ∈ E, (c j)^2 * |pair s (g i) (g j)| ≤
      R * ∑ i ∈ E, (c i)^2 := by
    rw [sum_comm]
    refine le_trans (le_of_eq ?_) hrow
    exact sum_congr rfl fun i _ => sum_congr rfl fun j _ => by rw [pair_swap]
  rw [gram_expand]
  apply (mul_le_mul_iff_right₀ (show (0 : ℝ) < 2 by norm_num)).mp
  calc
    _ ≤ ∑ i ∈ E, ∑ j ∈ E, ((c i)^2 * |pair s (g i) (g j)| +
          (c j)^2 * |pair s (g i) (g j)|) := by
      simp only [mul_sum]
      exact sum_le_sum fun i _ => sum_le_sum fun j _ => cross_square _ _ _
    _ ≤ _ := by simp only [sum_add_distrib]; linarith

/-- Fixed-vector Bessel estimate from the absolute row sum. -/
theorem gram_bessel (s : Finset α) (E : Finset ι) (g : ι → α → ℝ)
    {R : ℝ} (hR : 0 ≤ R) (h : ∀ i ∈ E, ∑ j ∈ E, |pair s (g i) (g j)| ≤ R) (f : α → ℝ) :
    ∑ i ∈ E, (pair s f (g i))^2 ≤ R * mass s f := by
  let c (i : ι) := pair s f (g i)
  let w (n : α) := ∑ i ∈ E, c i * g i n
  have hw : pair s f w = ∑ i ∈ E, (c i)^2 := by
    unfold pair w
    simp only [mul_sum]
    rw [sum_comm]
    refine sum_congr rfl ?_
    intro i _
    conv_rhs => rw [sq]; rhs; unfold c pair
    rw [mul_sum]
    exact sum_congr rfl fun n _ => by ring
  have hc := (pair_sq s f w).trans (mul_le_mul_of_nonneg_left
    (gram_energy s E g h c) (mass_nonneg s f))
  rw [hw] at hc
  change (∑ i ∈ E, (c i)^2) ≤ _
  rcases (show 0 ≤ ∑ i ∈ E, (c i)^2 from sum_nonneg fun _ _ => sq_nonneg _).eq_or_lt with hz|hz
  · rw [← hz]
    exact mul_nonneg hR (mass_nonneg s f)
  · apply (mul_le_mul_iff_left₀ hz).mp
    simpa only [sq, mul_assoc, mul_comm, mul_left_comm] using hc

def rounded (i l : ℕ) := i / (2^l) * 2^l

/-- A binary layer either contributes nothing or one full aligned block. -/
theorem rounded_step (i l : ℕ) : rounded i (l+1) = rounded i l ∨
    ∃ j < i, rounded i (l+1) = j*2^l ∧ rounded i l = (j+1)*2^l := by
  let q := i / (2^l)
  have hm : rounded i (l+1) = (q / 2 * 2)*2^l := by
    unfold rounded q
    rw [pow_succ, ← Nat.div_div_eq_div_mul]
    ring
  have hb : rounded i l = q * 2^l := rfl
  have hq : q ≤ i := Nat.div_le_self _ _
  rw [hm,hb]
  rcases (show q / 2 * 2 = q ∨ q / 2 * 2 + 1 = q by omega) with h|h
  · exact Or.inl (by rw [h])
  · exact Or.inr ⟨q / 2 * 2, by omega, rfl, by rw [h]⟩

theorem layer_bound {i m : ℕ} (him : i ≤ m)
    (s : Finset α) (f : ℕ → α → ℝ) (g : α → ℝ) (l : ℕ) :
    (pair s (f (rounded i l)) g - pair s (f (rounded i (l+1))) g)^2 ≤
      ∑ j ∈ range m, (pair s (f ((j+1)*2^l) - f (j*2^l)) g)^2 := by
  rcases rounded_step i l with h | ⟨j,hj,hr,hl⟩
  · rw [h, sub_self, zero_pow (by decide : 2 ≠ 0)]
    exact sum_nonneg fun _ _ => sq_nonneg _
  · rw [hr,hl,← pair_sub]
    exact single_le_sum (f := fun t : ℕ =>
      (pair s (f ((t+1)*2^l) - f (t*2^l)) g)^2)
      (fun _ _ => sq_nonneg _) (mem_range.mpr (lt_of_lt_of_le hj him))

theorem prefix_bound {i k m : ℕ} (him : i ≤ m) (hk : m < 2^k)
    (s : Finset α) (f : ℕ → α → ℝ) (hf : f 0 = 0) (g : α → ℝ) :
    (pair s (f i) g)^2 ≤ (k:ℝ) * ∑ l ∈ range k,
      ∑ j ∈ range m, (pair s (f ((j+1)*2^l) - f (j*2^l)) g)^2 := by
  let b (l : ℕ) := pair s (f (rounded i l)) g
  have bk : b k = 0 := by
    simp [b, rounded, Nat.div_eq_of_lt (lt_of_le_of_lt him hk), hf, pair]
  have b0 : b 0 = pair s (f i) g := by simp [b, rounded]
  have H := sum_mul_sq_le_sq_mul_sq (range k) (fun _ => (1:ℝ)) (fun l => b l - b (l+1))
  simp only [one_mul, one_pow, sum_const, card_range, nsmul_eq_mul, mul_one,
    sum_range_sub' b, b0, bk, sub_zero] at H
  refine H.trans (mul_le_mul_of_nonneg_left ?_ (by positivity))
  exact sum_le_sum fun l _ => layer_bound him s f g l

/-- Moving left vector. The hypotheses are the Gram row bound and the square
variation at each aligned scale. The left sequence can be extended constantly
past the last sample to interpret the last few blocks. -/
theorem moving_bessel (s : Finset α) (E : Finset ℕ) (f g : ℕ → α → ℝ)
    {R V : ℝ} {m k : ℕ} (hR : 0 ≤ R) (hk : m < 2^k)
    (he : ∀ i ∈ E, i ≤ m) (hf : f 0 = 0)
    (hrow : ∀ i ∈ E, ∑ j ∈ E, |pair s (g i) (g j)| ≤ R)
    (hv : ∀ l ∈ range k, ∑ j ∈ range m, mass s (f ((j+1)*2^l) - f (j*2^l)) ≤ V) :
    ∑ i ∈ E, (pair s (f i) (g i))^2 ≤ (k:ℝ)^2 * R * V := by
  calc
    _ ≤ ∑ i ∈ E, (k:ℝ) * ∑ l ∈ range k, ∑ j ∈ range m,
        (pair s (f ((j+1)*2^l) - f (j*2^l)) (g i))^2 :=
      sum_le_sum fun i hi => prefix_bound (he i hi) hk s f hf (g i)
    _ ≤ (k:ℝ) * ∑ _l ∈ range k, R * V := by
      rw [← mul_sum, sum_comm]
      refine mul_le_mul_of_nonneg_left (sum_le_sum ?_) (by positivity)
      intro l hl
      rw [sum_comm]
      refine le_trans ?_ (mul_le_mul_of_nonneg_left (hv l hl) hR)
      rw [mul_sum]
      exact sum_le_sum fun j _ => gram_bessel s E g hR hrow _
    _ = _ := by rw [sum_const, card_range, nsmul_eq_mul]; ring

/-- Count any selected sample exceeding a fixed threshold. -/
theorem exceptional_sample (s : Finset α) (E : Finset ℕ) (f g : ℕ → α → ℝ)
    {P Q V t : ℝ} {m k : ℕ} (hP : 0 ≤ P) (hQ : 0 ≤ Q) (ht : 0 ≤ t)
    (hk : m < 2^k) (he : ∀ i ∈ E, i ≤ m) (hf : f 0 = 0)
    (diag : ∀ i ∈ E, mass s (g i) ≤ P)
    (cross : ∀ i ∈ E, ∀ j ∈ E, i ≠ j → |pair s (g i) (g j)| ≤ Q)
    (hv : ∀ l ∈ range k, ∑ j ∈ range m, mass s (f ((j+1)*2^l) - f (j*2^l)) ≤ V)
    (bad : ∀ i ∈ E, t ≤ |pair s (f i) (g i)|) :
    E.card * t^2 ≤ (k:ℝ)^2 * (P + E.card * Q) * V := by
  have hrow := row_bound s E g hQ diag cross
  refine le_trans ?_ (moving_bessel s E f g (by positivity) hk he hf hrow hv)
  calc
    _ = ∑ _i ∈ E, t^2 := by rw [sum_const,nsmul_eq_mul]
    _ ≤ _ := sum_le_sum fun i hi => by
      simpa only [sq_abs] using pow_le_pow_left₀ ht (bad i hi) 2


/-- A prefix on a second coordinate. The rank may be shared by many points. -/
def gate (rank : α → ℕ) (b : ℕ) (f : α → ℝ) : α → ℝ :=
  fun n => if rank n < b then f n else 0

theorem gate_zero (rank : α → ℕ) (f : α → ℝ) : gate rank 0 f = 0 := by
  ext n
  simp [gate]

theorem gate_sub (rank : α → ℕ) (b : ℕ) (f h : α → ℝ) :
    gate rank b f - gate rank b h = gate rank b (f-h) := by
  ext n
  by_cases he : rank n < b <;> simp [gate, he]

theorem gate_mass (s : Finset α) (rank : α → ℕ) (b : ℕ) (f : α → ℝ) :
    mass s (gate rank b f) ≤ mass s f := by
  refine sum_le_sum ?_
  intro n _
  by_cases h : rank n < b
  · simp [gate,h]
  · simpa [gate,h] using sq_nonneg (f n)

theorem gate_difference_mass (s : Finset α) (rank : α → ℕ) {a b : ℕ}
    (hab : a ≤ b) (f : α → ℝ) :
    mass s (gate rank b f - gate rank a f) =
       mass s (gate rank b f) - mass s (gate rank a f) := by
  unfold mass
  rw [← sum_sub_distrib]
  refine sum_congr rfl ?_
  intro n _
  by_cases h : rank n < a
  · simp [gate, h, lt_of_lt_of_le h hab]
  · simp [gate, h]

/-- At every scale, prefix differences occupy disjoint rank classes. -/
theorem gate_layers (s : Finset α) (rank : α → ℕ) (f : α → ℝ) (m l : ℕ) :
    ∑ j ∈ range m, mass s (gate rank ((j+1)*2^l) f - gate rank (j*2^l) f) ≤
       mass s f := by
  let w := fun j : ℕ => mass s (gate rank (j*2^l) f)
  calc
    _ = ∑ j ∈ range m, (w (j+1) - w j) := by
      refine sum_congr rfl ?_
      intro j _
      exact gate_difference_mass s rank (Nat.mul_le_mul_right _ (Nat.le_succ j)) f
    _ = w m - w 0 := sum_range_sub w m
    _ ≤ w m := sub_le_self _ (mass_nonneg s _)
    _ ≤ _ := gate_mass s rank _ f

/-- Each right vector can choose its own prefix of a common ranking. -/
theorem gate_bessel (s : Finset α) (E : Finset ι) (rank : α → ℕ)
    (b : ι → ℕ) (f : α → ℝ) (g : ι → α → ℝ)
    {R : ℝ} {m k : ℕ} (hR : 0 ≤ R) (hk : m < 2^k)
    (hb : ∀ i ∈ E, b i ≤ m)
    (hrow : ∀ i ∈ E, ∑ j ∈ E, |pair s (g i) (g j)| ≤ R) :
    ∑ i ∈ E, (pair s (gate rank (b i) f) (g i))^2 ≤ (k:ℝ)^2 * R * mass s f := by
  calc
    _ ≤ ∑ i ∈ E, (k:ℝ) * ∑ l ∈ range k, ∑ j ∈ range m,
        (pair s (gate rank ((j+1)*2^l) f - gate rank (j*2^l) f) (g i))^2 :=
      sum_le_sum fun i hi =>
        prefix_bound (hb i hi) hk s (fun t => gate rank t f) (gate_zero rank f) (g i)
    _ ≤ (k:ℝ) * ∑ _l ∈ range k, R * mass s f := by
      rw [← mul_sum, sum_comm]
      refine mul_le_mul_of_nonneg_left (sum_le_sum ?_) (by positivity)
      intro l _
      rw [sum_comm]
      refine le_trans ?_ (mul_le_mul_of_nonneg_left (gate_layers s rank f m l) hR)
      rw [mul_sum]
      exact sum_le_sum fun j _ => gram_bessel s E g hR hrow _
    _ = _ := by rw [sum_const, card_range, nsmul_eq_mul]; ring

/-- Two moving coordinates, one ordered, the other chosen independently. -/
theorem moving_gate_bessel (s : Finset α) (E : Finset ℕ)
    (rank : α → ℕ) (b : ℕ → ℕ) (f g : ℕ → α → ℝ)
    {R V : ℝ} {m k r t : ℕ} (hR : 0 ≤ R) (hk : m < 2^k) (ht : r < 2^t)
    (he : ∀ i ∈ E, i ≤ m) (hb : ∀ i ∈ E, b i ≤ r) (hf : f 0 = 0)
    (hrow : ∀ i ∈ E, ∑ j ∈ E, |pair s (g i) (g j)| ≤ R)
    (hv : ∀ l ∈ range k, ∑ j ∈ range m, mass s (f ((j+1)*2^l) - f (j*2^l)) ≤ V) :
    ∑ i ∈ E, (pair s (gate rank (b i) (f i)) (g i))^2 ≤
        (k:ℝ)^2 * (t:ℝ)^2 * R * V := by
  calc
    _ ≤ ∑ i ∈ E, (k:ℝ) * ∑ l ∈ range k, ∑ j ∈ range m,
        (pair s (gate rank (b i) (f ((j+1)*2^l) - f (j*2^l))) (g i))^2 := by
      refine sum_le_sum ?_
      intro i hi
      have hz : gate rank (b i) (f 0) = 0 := by ext n; simp [gate,hf]
      simpa only [gate_sub] using
        prefix_bound (he i hi) hk s (fun x => gate rank (b i) (f x)) hz (g i)
    _ ≤ (k:ℝ) * ∑ _l ∈ range k, ((t:ℝ)^2 * R) * V := by
      rw [← mul_sum, sum_comm]
      refine mul_le_mul_of_nonneg_left (sum_le_sum ?_) (by positivity)
      intro l hl
      rw [sum_comm]
      refine le_trans ?_ (mul_le_mul_of_nonneg_left (hv l hl)
        (mul_nonneg (sq_nonneg (t:ℝ)) hR))
      rw [mul_sum]
      exact sum_le_sum fun j _ => gate_bessel s E rank b _ g hR ht hb hrow
    _ = _ := by rw [sum_const, card_range, nsmul_eq_mul]; ring

theorem moving_interval_bessel (s : Finset α) (E : Finset ℕ)
    (rank : α → ℕ) (a b : ℕ → ℕ) (f g : ℕ → α → ℝ)
    {R V : ℝ} {m k r t : ℕ} (hR : 0 ≤ R) (hk : m < 2^k) (ht : r < 2^t)
    (he : ∀ i ∈ E, i ≤ m) (ha : ∀ i ∈ E, a i ≤ r) (hb : ∀ i ∈ E, b i ≤ r)
    (hf : f 0 = 0) (hrow : ∀ i ∈ E, ∑ j ∈ E, |pair s (g i) (g j)| ≤ R)
    (hv : ∀ l ∈ range k, ∑ j ∈ range m, mass s (f ((j+1)*2^l) - f (j*2^l)) ≤ V) :
    ∑ i ∈ E, (pair s (gate rank (b i) (f i) - gate rank (a i) (f i)) (g i))^2 ≤
        4 * (k:ℝ)^2 * (t:ℝ)^2 * R * V := by
  have h1 := moving_gate_bessel s E rank a f g hR hk ht he ha hf hrow hv
  have h2 := moving_gate_bessel s E rank b f g hR hk ht he hb hf hrow hv
  calc
    _ ≤ ∑ i ∈ E, 2 * ((pair s (gate rank (a i) (f i)) (g i))^2 +
        (pair s (gate rank (b i) (f i)) (g i))^2) := by
      refine sum_le_sum ?_
      intro i _
      rw [pair_sub]
      nlinarith [sq_nonneg (pair s (gate rank (b i) (f i)) (g i) +
        pair s (gate rank (a i) (f i)) (g i))]
    _ ≤ _ := by rw [← mul_sum, sum_add_distrib]; linarith

#print axioms gate_zero
#print axioms gate_sub
#print axioms gate_mass
#print axioms gate_difference_mass
#print axioms gate_layers
#print axioms gate_bessel
#print axioms moving_gate_bessel
#print axioms moving_interval_bessel


/-- One-based indexing of a finite subsequence of actual exceptional targets. -/
def isSample (B : Finset ℕ) (m : ℕ) (u : ℕ → ℕ) : Prop :=
  (∀ i ∈ Icc 1 m, u i ∈ B) ∧
  ∀ i ∈ Icc 1 m, ∀ j ∈ Icc 1 m, i < j → u i < u j

theorem select_sample (B : Finset ℕ) {m : ℕ} (hm : m ≤ B.card) :
    ∃ u, isSample B m u := by
  let u (i : ℕ) := if h : i-1 < m then B.orderEmbOfCardLe hm ⟨i-1,h⟩ else 0
  refine ⟨u, ?_, ?_⟩
  · intro i hi
    rw [mem_Icc] at hi
    dsimp [u]
    rw [dite_eq_left (by omega : i-1 < m)]
    exact orderEmbOfCardLe_mem _ _ _
  · intro i hi j hj hij
    rw [mem_Icc] at hi hj
    dsimp [u]
    rw [dite_eq_left (by omega : i-1 < m), dite_eq_left (by omega : j-1 < m)]
    exact (B.orderEmbOfCardLe hm).strictMono (Fin.lt_def.mpr (by dsimp; omega))

def extension (F : ℕ → α → ℝ) (u : ℕ → ℕ) (m i : ℕ) : α → ℝ :=
  if i = 0 then 0 else F (u (min i m))

/-- A square-variation estimate is needed only for disjoint pairs of endpoints
in increasing order. The analytic bound for it is supplied separately. -/
def sampleVariation (s : Finset α) (B : Finset ℕ) (F : ℕ → α → ℝ)
    (k : ℕ) (V : ℝ) : Prop :=
  ∀ m < 2^k, ∀ u, isSample B m u → ∀ l ∈ range k,
    ∑ j ∈ range m, mass s (extension F u m ((j+1)*2^l) -
      extension F u m (j*2^l)) ≤ V

/-- If m targets are exceptional, take the first m in order and apply
the moving Gram bound. Score can be the absolute value of a complex integral. -/
theorem selected_count (s : Finset α) (B : Finset ℕ) (F G : ℕ → α → ℝ)
    (score : ℕ → ℝ) {k m : ℕ} {P Q V t err : ℝ}
    (hP : 0 ≤ P) (hQ : 0 ≤ Q) (ht : 0 ≤ t)
    (hm : m ≤ B.card) (hk : m < 2^k)
    (diag : ∀ i ∈ B, mass s (G i) ≤ P)
    (cross : ∀ i ∈ B, ∀ j ∈ B, i ≠ j → |pair s (G i) (G j)| ≤ Q)
    (hv : sampleVariation s B F k V)
    (comparison : ∀ i ∈ B, score i ≤ |pair s (F i) (G i)| + err)
    (bad : ∀ i ∈ B, t + err ≤ score i) :
    (m:ℝ) * t^2 ≤ (k:ℝ)^2 * (P + m * Q) * V := by
  obtain ⟨u, hu⟩ := select_sample B hm
  have distinct : ∀ i ∈ Icc 1 m, ∀ j ∈ Icc 1 m, i ≠ j → u i ≠ u j := by
    intro i hi j hj hij
    rcases lt_or_gt_of_ne hij with h|h
    · exact (hu.2 i hi j hj h).ne
    · exact (hu.2 j hj i hi h).ne'
  have hx := exceptional_sample s (Icc 1 m) (extension F u m) (fun i => G (u i))
    hP hQ ht hk (fun i hi => (mem_Icc.mp hi).2) (by simp [extension])
    (fun i hi => diag (u i) (hu.1 i hi))
    (fun i hi j hj h =>
      cross _ (hu.1 i hi) _ (hu.1 j hj) (distinct i hi j hj h)) (hv m hk u hu)
  have hbad : ∀ i ∈ Icc 1 m,
      t ≤ |pair s (extension F u m i) (G (u i))| := by
    intro i hi
    have hi' := mem_Icc.mp hi
    have h := (bad _ (hu.1 i hi)).trans (comparison _ (hu.1 i hi))
    rw [extension, ite_eq_right (by omega : i ≠ 0), min_eq_left hi'.2]
    exact le_of_add_le_add_right h
  simpa only [Nat.card_Icc, Nat.add_sub_cancel] using hx hbad

/-- Absorb the off-diagonal term first. The sample limit then gives an
upper bound on the whole exceptional set, of arbitrary original size. -/
theorem bootstrap_count (B : Finset ℕ) {k : ℕ} {P Q V t : ℝ}
    (sparse : ∀ m ≤ B.card, m < 2^k →
      (m:ℝ)*t^2 ≤ (k:ℝ)^2 * (P + m*Q) * V)
    (small : 2*(k:ℝ)^2*Q*V ≤ t^2)
    (room : 2*(k:ℝ)^2*P*V < ((2^k-1:ℕ):ℝ)*t^2) :
    B.card < 2^k ∧ (B.card:ℝ)*t^2 ≤ 2*(k:ℝ)^2*P*V := by
  have bound : ∀ m ≤ B.card, m < 2^k → (m:ℝ)*t^2 ≤ 2*(k:ℝ)^2*P*V := by
    intro m hm hk
    have hs := mul_le_mul_of_nonneg_left small (Nat.cast_nonneg (α := ℝ) m)
    linarith [sparse m hm hk]
  have few : B.card < 2^k := by
    by_contra! h
    have hpow : (0:ℕ) < 2^k := by positivity
    exact (not_le.mpr room) (bound (2^k-1) (by omega) (by omega))
  exact ⟨few, bound _ le_rfl few⟩

theorem exceptional_count (s : Finset α) (B : Finset ℕ) (F G : ℕ → α → ℝ)
    (score : ℕ → ℝ) {k : ℕ} {P Q V t err : ℝ}
    (hP : 0 ≤ P) (hQ : 0 ≤ Q) (ht : 0 ≤ t)
    (diag : ∀ i ∈ B, mass s (G i) ≤ P)
    (cross : ∀ i ∈ B, ∀ j ∈ B, i ≠ j → |pair s (G i) (G j)| ≤ Q)
    (hv : sampleVariation s B F k V)
    (comparison : ∀ i ∈ B, score i ≤ |pair s (F i) (G i)| + err)
    (bad : ∀ i ∈ B, t + err ≤ score i)
    (small : 2*(k:ℝ)^2*Q*V ≤ t^2)
    (room : 2*(k:ℝ)^2*P*V < ((2^k-1:ℕ):ℝ)*t^2) :
    B.card < 2^k ∧ (B.card:ℝ)*t^2 ≤ 2*(k:ℝ)^2*P*V := by
  exact bootstrap_count B (fun _ hm hk => selected_count s B F G score
    hP hQ ht hm hk diag cross hv comparison bad) small room

#print axioms select_sample
#print axioms selected_count
#print axioms bootstrap_count
#print axioms exceptional_count


section SignAverage

variable {γ : Type*} [Fintype γ] [DecidableEq γ]

def signAt (w : γ → Bool) (i : γ) : ℝ := if w i then 1 else -1

def toggle (i : γ) (w : γ → Bool) (j : γ) : Bool :=
  if i = j then !(w j) else w j

omit [Fintype γ] in
theorem toggle_twice (i : γ) : Function.Involutive (toggle i) := by
  intro w
  ext j
  by_cases h : i = j <;> simp [toggle,h]

omit [Fintype γ] [DecidableEq γ] in
theorem sign_self (i : γ) (w : γ → Bool) :
    signAt w i * signAt w i = 1 := by
  cases h : w i <;> simp [signAt,h]

omit [Fintype γ] in
theorem sign_flip (i : γ) (w : γ → Bool) :
    signAt (toggle i w) i = - signAt w i := by
  cases h : w i <;> simp [signAt,toggle,h]

theorem sign_orthogonal (i j : γ) :
    ∑ w : γ → Bool, signAt w i * signAt w j =
      if i = j then (Fintype.card (γ → Bool) : ℝ) else 0 := by
  by_cases h : i = j
  · subst j
    simp [sign_self]
  · rw [ite_eq_right h]
    let p := Function.Involutive.toPerm (toggle i) (toggle_twice i)
    have hflip := Equiv.sum_comp p (fun w => signAt w i * signAt w j)
    have hf : ∀ w : γ → Bool, signAt (p w) i *
        signAt (p w) j = -(signAt w i * signAt w j) := by
      intro w
      change signAt (toggle i w) i * signAt (toggle i w) j = _
      rw [sign_flip, neg_mul]
      simp [signAt,toggle,h]
    simp only [hf, sum_neg_distrib] at hflip
    linarith

def signedSum (w : γ → Bool) (x : γ → ℝ) : ℝ := ∑ i, signAt w i * x i

theorem sign_trace (x y : γ → ℝ) :
    ∑ w : γ → Bool, signedSum w x * signedSum w y =
      (Fintype.card (γ → Bool) : ℝ) * ∑ i, x i * y i := by
  calc
    _ = ∑ w : γ → Bool, ∑ i, ∑ j, (signAt w i * signAt w j) * (x i * y j) := by
      unfold signedSum
      refine sum_congr rfl ?_
      intro w _
      rw [sum_mul]
      refine sum_congr rfl ?_
      intro i _
      rw [mul_sum]
      exact sum_congr rfl fun j _ => by ring
    _ = _ := by
      rw [sum_comm, mul_sum]
      refine sum_congr rfl ?_
      intro i _
      rw [sum_comm]
      simp only [← sum_mul, sign_orthogonal, ite_mul, zero_mul]
      simp

def signedProjection (w : γ → Bool) (G : γ × α → ℝ) (n : α) :=
  signedSum w (fun c => G (c,n))

theorem signed_pair_sum (s : Finset α) (G H : γ × α → ℝ) :
    ∑ w : γ → Bool, pair s (signedProjection w G) (signedProjection w H) =
        (Fintype.card (γ → Bool) : ℝ) * pair (univ ×ˢ s) G H := by
  unfold pair signedProjection
  rw [sum_comm, sum_product]
  conv_rhs => rhs; rw [sum_comm]
  rw [mul_sum]
  exact sum_congr rfl fun _ _ => sign_trace _ _

/-- Lift a scalar Gram entry bound to the direct sum over all active cells.
The same signs are used on the two sides, even for distinct targets. -/
theorem lift_signed_bound (s : Finset α) (G H : γ × α → ℝ) {Q : ℝ}
    (h : ∀ w : γ → Bool, |pair s (signedProjection w G) (signedProjection w H)| ≤ Q) :
    |pair (univ ×ˢ s) G H| ≤ Q := by
  have hp : (0:ℝ) < (Fintype.card (γ → Bool) : ℝ) := Nat.cast_pos.mpr Fintype.card_pos
  have hl := sum_le_sum (s := univ) (fun w _ => (abs_le.mp (h w)).1)
  have hr := sum_le_sum (s := univ) (fun w _ => (abs_le.mp (h w)).2)
  rw [signed_pair_sum, sum_const,card_univ,nsmul_eq_mul] at hl hr
  exact abs_le.mpr ⟨(mul_le_mul_iff_right₀ hp).mp hl, (mul_le_mul_iff_right₀ hp).mp hr⟩

#print axioms toggle_twice
#print axioms sign_self
#print axioms sign_flip
#print axioms sign_orthogonal
#print axioms sign_trace
#print axioms signed_pair_sum
#print axioms lift_signed_bound

end SignAverage

section ActualIntervals

/-- A rank interval [a,b) contains the whole aligned block. -/
def fits (a b l j : ℕ) : Prop :=
  a ≤ j * 2^l ∧ (j+1)*2^l ≤ b

def maximalBlock (a b l j : ℕ) : Prop :=
  fits a b l j ∧ ¬ fits a b (l+1) (j/2)

theorem fits_path (a b l x : ℕ) :
    fits a b l (x/2^l) ↔ a ≤ rounded x l ∧ rounded x l + 2^l ≤ b := by
  unfold fits rounded
  rw [add_mul, one_mul]

theorem fits_of_parent {a b l x : ℕ} (h : fits a b (l+1) (x/2^(l+1))) :
    fits a b l (x/2^l) := by
  rw [fits_path] at h ⊢
  rw [pow_succ] at h
  rcases rounded_step x l with h1|⟨j,_,h1,h2⟩
  · omega
  · rw [add_mul, one_mul] at h2
    omega

theorem fits_of_ancestor {a b i j x : ℕ} (hij : i ≤ j)
    (h : fits a b j (x/2^j)) : fits a b i (x/2^i) := by
  induction j, hij using Nat.le_induction with
  | base => exact h
  | succ j _ ih => exact ih (fits_of_parent h)

theorem maximal_path (a b l x : ℕ) :
    maximalBlock a b l (x/2^l) ↔
      fits a b l (x/2^l) ∧ ¬ fits a b (l+1) (x/2^(l+1)) := by
  unfold maximalBlock
  rw [pow_succ, ← Nat.div_div_eq_div_mul]

theorem maximal_at_unique_layer {a b x i j : ℕ}
    (hi : maximalBlock a b i (x/2^i))
    (hj : maximalBlock a b j (x/2^j)) : i = j := by
  rw [maximal_path] at hi hj
  rcases lt_trichotomy i j with h|h|h
  · exact (hi.2 (fits_of_ancestor h hj.1)).elim
  · exact h
  · exact (hj.2 (fits_of_ancestor h hi.1)).elim

/-- Every selected rank lies in one and only one maximal dyadic block. -/
theorem maximal_cover {a b x k : ℕ} (ha : a ≤ x) (hb : x < b) (hk : b ≤ 2^k) :
    ∃! l, l ≤ k ∧ maximalBlock a b l (x/2^l) := by
  classical
  let P := fun l => fits a b l (x/2^l)
  let l := Nat.findGreatest P k
  have h0 : P 0 := by simpa [P,fits] using And.intro ha (show x+1 ≤ b by omega)
  have hl : l ≤ k := Nat.findGreatest_le k
  have hfit : P l := Nat.findGreatest_spec (Nat.zero_le _) h0
  have hn : ¬ P (l+1) := by
    rcases hl.eq_or_lt with he | hlt
    · intro he'
      change fits a b (l+1) (x/2^(l+1)) at he'
      rw [fits_path, he, pow_succ] at he'
      have : 0 < 2^k := by positivity
      omega
    · exact Nat.findGreatest_is_greatest (Nat.lt_succ_self l) hlt
  have hm := (maximal_path a b l x).mpr ⟨hfit, hn⟩
  exact ⟨l, ⟨hl,hm⟩, fun _ h => maximal_at_unique_layer h.2 hm⟩

theorem parent_bounds (a b l j : ℕ) :
    fits a b (l+1) (j/2) ↔
      a ≤ (j/2 * 2) * 2^l ∧ (j/2 * 2 + 2) * 2^l ≤ b := by
  unfold fits
  rw [pow_succ, mul_comm (2^l) 2, ← mul_assoc, ← mul_assoc, add_mul, one_mul]

/-- At one layer no two maximal blocks have the same parity. -/
theorem maximal_parity {a b l j t : ℕ} (hj : maximalBlock a b l j)
    (ht : maximalBlock a b l t) (hp : j%2 = t%2) : j = t := by
  have step : ∀ u v, maximalBlock a b l u → maximalBlock a b l v →
      u%2 = v%2 → u < v → False := by
    intro u v hu hv hp' huv
    have hc : ∀ i k : ℕ, i ≤ k → i*2^l ≤ k*2^l := fun _ _ h =>
      Nat.mul_le_mul_right _ h
    rcases (show u%2 = 0 ∨ u%2 = 1 by omega) with he | he
    · apply hu.2
      rw [parent_bounds]
      exact ⟨hu.1.1.trans (hc _ _ (by omega)), (hc _ (v+1) (by omega)).trans hv.1.2⟩
    · apply hv.2
      rw [parent_bounds]
      exact ⟨hu.1.1.trans (hc _ _ (by omega)), (hc _ (v+1) (by omega)).trans hv.1.2⟩
  exact le_antisymm (le_of_not_gt (step t j ht hj hp.symm))
    (le_of_not_gt (step j t hj ht hp))

theorem disjoint_block_keys {a b c d l i j : ℕ} (hbc : b ≤ c)
    (hi : fits a b l i) (hj : fits c d l j) : i < j := by
  by_contra! h
  have hv : 0 < 2^l := by positivity
  have hlt := Nat.mul_lt_mul_of_pos_right (Nat.lt_succ_of_le h) hv
  exact not_le_of_gt hlt (hi.2.trans (hbc.trans hj.1))

#print axioms fits_path
#print axioms fits_of_parent
#print axioms fits_of_ancestor
#print axioms maximal_path
#print axioms maximal_at_unique_layer
#print axioms maximal_cover
#print axioms parent_bounds
#print axioms maximal_parity
#print axioms disjoint_block_keys

end ActualIntervals

section VectorWeights

/-- Masking the coordinates cannot enlarge the Cauchy bound, even if
    each coordinate uses its own interval. -/
theorem coordinate_bound (s : Finset α) (v w : α → ℝ)
    (hv : mass s v ≤ 1) (hw : mass s w ≤ 1) :
    ∑ i ∈ s, |v i * w i| ≤ 1 := by
  have hc := sum_mul_sq_le_sq_mul_sq s (fun i => |v i|) (fun i => |w i|)
  simp only [sq_abs, ← abs_mul] at hc
  have hb := mul_le_mul hv hw (mass_nonneg s w) zero_le_one
  unfold mass at hb
  nlinarith

theorem projection_bound (s : Finset α) (v w : α → ℝ)
    (hv : mass s v ≤ 1) (hw : mass s w ≤ 1) (mask : α → Bool) :
    |∑ i ∈ s, if mask i then v i * w i else 0| ≤ 1 := by
  refine (abs_sum_le_sum_abs _ _).trans (le_trans ?_ (coordinate_bound s v w hv hw))
  refine sum_le_sum ?_
  intro i _
  cases h : mask i <;> simp
  exact mul_nonneg (abs_nonneg _) (abs_nonneg _)

/-- Injective assignment to the cells preserves the sum of squares. -/
theorem assignment_mass [DecidableEq α] (J : Finset ι) (key : ι → α)
    (hkey : Set.InjOn key ↑J) (w : ι → ℝ) (G : α → ℝ)
    (hg : ∀ i ∈ J, G (key i) = w i) :
    mass (J.image key) G = mass J w := by
  unfold mass
  rw [sum_image hkey]
  exact sum_congr rfl fun i hi => by rw [hg i hi]

/-- Apply the scalar correlation estimate after expanding the squared
    vector norm. The coefficient of every difference still has modulus ≤ 1. -/
theorem vector_expansion (s : Finset α) (E : Finset ι) (z : ι → α → ℝ) (c : ι → ℝ)
    (h : ∀ i ∈ E, mass s (z i) ≤ 1) :
    mass s (fun a => ∑ i ∈ E, c i * z i a) =
      (∑ i ∈ E, ∑ j ∈ E, c i * c j * pair s (z i) (z j)) ∧
    ∀ i ∈ E, ∀ j ∈ E, |pair s (z i) (z j)| ≤ 1 := by
  refine ⟨gram_expand s E z c, ?_⟩
  intro i hi j hj
  exact (abs_sum_le_sum_abs _ _).trans (coordinate_bound s _ _ (h i hi) (h j hj))

/-- The cost of many intervals in 012 (6) depends on the largest number
    of boundary labels per interval, and on the combined mass. -/
theorem boundary_cost (E : Finset ι) (J : ι → Finset α)
    (u v err : ι → ℝ) (labels weight : ι → α → ℝ)
    (hw : ∀ i ∈ E, ∀ j ∈ J i, 0 ≤ weight i j)
    (hn : ∀ i ∈ E, ∀ j ∈ J i, labels i j ≤ (u i)^2)
    (hv : ∀ i ∈ E, 0 ≤ v i ∧ ∑ j ∈ J i, weight i j ≤ (v i)^2)
    (hu : ∀ i ∈ E, 0 ≤ u i)
    (he : ∀ i ∈ E, (err i)^2 ≤ ∑ j ∈ J i, labels i j * weight i j) :
    (∑ i ∈ E, |err i|)^2 ≤ mass E u * mass E v := by
  refine le_trans ?_ (sum_mul_sq_le_sq_mul_sq E u v)
  have hc : ∀ i ∈ E, |err i| ≤ u i * v i := by
    intro i hi
    have hsq : (err i)^2 ≤ (u i * v i)^2 := by
      rw [mul_pow]
      refine (he i hi).trans (le_trans ?_ (mul_le_mul_of_nonneg_left
        (hv i hi).2 (sq_nonneg (u i))))
      rw [mul_sum]
      exact sum_le_sum fun j hj => mul_le_mul_of_nonneg_right (hn i hi j hj) (hw i hi j hj)
    nlinarith [sq_abs (err i), mul_nonneg (hu i hi) (hv i hi).1]
  exact pow_le_pow_left₀ (sum_nonneg fun _ _ => abs_nonneg _) (sum_le_sum hc) _

#print axioms coordinate_bound
#print axioms projection_bound
#print axioms assignment_mass
#print axioms vector_expansion
#print axioms boundary_cost

end VectorWeights

#print axioms mass_nonneg
#print axioms pair_swap
#print axioms pair_sub
#print axioms pair_sq
#print axioms row_bound
#print axioms gram_expand
#print axioms cross_square
#print axioms gram_energy
#print axioms gram_bessel
#print axioms rounded_step
#print axioms layer_bound
#print axioms prefix_bound
#print axioms moving_bessel
#print axioms exceptional_sample

end GoldbachCollab.ShiftGram
end
