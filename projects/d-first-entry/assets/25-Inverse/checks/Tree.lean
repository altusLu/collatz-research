import Std

/-!
A finite part of the inverse-tree argument for the shortcut Collatz map.
No external proof packages or data files. Witnesses are checked by the kernel.
Run with Lean 4.19.0. The finite lemmas use arbitrary depths unless a specific certificate is stated.
-/
namespace InverseTree

def step (x : Nat) : Nat := if x % 2 = 0 then x / 2 else (3*x+1)/2

def terminal : Nat → Nat → Nat
  | 0, x => x
  | n+1, x => step (terminal n x)

def odds : Nat → Nat → Nat
  | 0, _ => 0
  | n+1, x => odds n x + (terminal n x) % 2

theorem pos {x : Nat} (hx : 0 < x) (n : Nat) : 0 < terminal n x := by
  induction n with
  | zero => exact hx
  | succ n ih => simp only [terminal, step]; split <;> omega

theorem unit {x : Nat} (hx : x % 3 ≠ 0) (n : Nat) : terminal n x % 3 ≠ 0 := by
  induction n with
  | zero => exact hx
  | succ n ih => simp only [terminal, step]; split <;> omega

theorem odds_le (n x : Nat) : odds n x ≤ n := by
  induction n with
  | zero => simp [odds]
  | succ n ih => rw [odds]; omega

/-- Adding a multiple of 2^n preserves the word and translates the target. -/
theorem lift_word (n x k : Nat) :
    odds n (x + 2^n*k) = odds n x ∧
    terminal n (x + 2^n*k) = terminal n x + 3^(odds n x)*k := by
  induction n generalizing k with
  | zero => simp [odds, terminal]
  | succ n ih =>
    have h := ih (2*k)
    rw [Nat.pow_succ 2, Nat.mul_assoc]
    have trans : terminal n (x + 2^n*(2*k)) =
        terminal n x + 2*(3^(odds n x)*k) := by
      rw [h.2, Nat.mul_left_comm]
    simp only [odds, terminal, trans, h.1, step]
    rcases (show terminal n x % 2 = 0 ∨ terminal n x % 2 = 1 by omega) with e | e
    · rw [e, Nat.add_zero]
      split <;> split <;> omega
    · rw [e, Nat.pow_succ', Nat.mul_assoc 3]
      split <;> split <;> omega

/-- The least positive residues, including 2^n itself, land in a full
    positive interval of representatives modulo 3^(odd count). -/
theorem short_target (n c : Nat) (hc : 0 < c) (hc' : c ≤ 2^n) :
    terminal n c ≤ 3^(odds n c) := by
  induction n generalizing c with
  | zero => simpa [terminal, odds] using hc'
  | succ n ih =>
    rw [Nat.pow_succ 2] at hc'
    have h : terminal n c ≤ 2*3^(odds n c) := by
      by_cases h0 : c ≤ 2^n
      · have := ih c hc h0
        omega
      · let x := c - 2^n
        have hs := ih x (by dsimp [x]; omega) (by dsimp [x]; omega)
        have tr := lift_word n x 1
        rw [show x + 2^n*1 = c by dsimp [x]; omega] at tr
        rw [tr.1, tr.2]
        omega
    rw [odds, terminal]
    unfold step
    split
    · rename_i e
      rw [e, Nat.add_zero]
      omega
    · have e : terminal n c % 2 = 1 := by omega
      rw [e, Nat.pow_succ]
      omega

/-- A parity word, indexed by time. Coordinates at and after n are ignored. -/
def matchesWord (n x : Nat) (w : Nat → Nat) :=
  ∀ i, i < n → terminal i x % 2 = w i

theorem same_bits (n x k : Nat) (w : Nat → Nat) :
    matchesWord n (x + 2^n*k) w ↔ matchesWord n x w := by
  have parity (i : Nat) (lt : i < n) :
      terminal i (x + 2^n*k) % 2 = terminal i x % 2 := by
    have eq : 2^n*k = 2^i*(2*(2^(n-(i+1))*k)) := by
      calc
        _ = 2^(i+1+(n-(i+1)))*k := by rw [show i+1+(n-(i+1)) = n by omega]
        _ = _ := by rw [Nat.pow_add, Nat.pow_succ, Nat.mul_assoc, Nat.mul_assoc]
    rw [eq, (lift_word i x _).2, Nat.mul_left_comm (3^_) 2]
    omega
  exact ⟨fun h i lt => (parity i lt).symm.trans (h i lt),
         fun h i lt => (parity i lt).trans (h i lt)⟩

theorem flip (n x : Nat) :
    terminal n (x + 2^n) % 2 = 1 - terminal n x % 2 := by
  have hp (a : Nat) : 3^a % 2 = 1 := by
    induction a with
    | zero => decide
    | succ a ih => rw [Nat.pow_succ]; omega
  have h := (lift_word n x 1).2
  simp only [Nat.mul_one] at h
  rw [h]
  have := hp (odds n x)
  omega

/-- Exactly one of the positive representatives realizes a given parity vector. -/
theorem word_unique (n : Nat) (w : Nat → Nat) (hw : ∀ i, i < n → w i < 2) :
    ∃ x, 0 < x ∧ x ≤ 2^n ∧ matchesWord n x w ∧
       ∀ y, 0 < y → y ≤ 2^n → matchesWord n y w → y = x := by
  induction n with
  | zero =>
    refine ⟨1, by decide, by decide, fun i h => by omega, ?_⟩
    intro y lo hi _
    simp at hi
    omega
  | succ n ih =>
    obtain ⟨x, lo, hi, hx, hu⟩ := ih (fun i h => hw i (by omega))
    have small (y : Nat) (hy : matchesWord (n+1) y w) : matchesWord n y w :=
      fun i h => hy i (by omega)
    have casesY (y : Nat) (ly : 0 < y) (uy : y ≤ 2^(n+1))
        (hy : matchesWord (n+1) y w) : y = x ∨ y = x + 2^n := by
      by_cases h : y ≤ 2^n
      · exact Or.inl (hu _ ly h (small _ hy))
      · rw [Nat.pow_succ] at uy
        have r := same_bits n (y-2^n) 1 w
        rw [Nat.mul_one, Nat.sub_add_cancel (by omega : 2^n ≤ y)] at r
        have := hu (y-2^n) (by omega) (by omega) (r.mp (small _ hy))
        omega
    have extend (u : Nat) (hs : matchesWord n u w)
        (eq : terminal n u % 2 = w n) : matchesWord (n+1) u w := by
      intro i lt
      by_cases e : i = n
      · exact e.symm ▸ eq
      · exact hs i (by omega)
    have bit := hw n (by omega)
    by_cases hx' : terminal n x % 2 = w n
    · refine ⟨x, lo, by rw [Nat.pow_succ]; omega, extend _ hx hx', ?_⟩
      intro y ly uy hy
      rcases casesY y ly uy hy with h|h
      · exact h
      · have ht := hy n (by omega)
        rw [h, flip] at ht
        omega
    · have r := same_bits n x 1 w
      rw [Nat.mul_one] at r
      refine ⟨x+2^n, by omega, by rw [Nat.pow_succ]; omega,
        extend _ (r.mpr hx) (by rw [flip]; omega), ?_⟩
      intro y ly uy hy
      rcases casesY y ly uy hy with h|h
      · subst y
        exact False.elim (hx' (hy n (by omega)))
      · exact h

def rep (n x : Nat) : Nat := (x-1) % 2^n + 1

def source (n a c y : Nat) : Nat := c + 2^n*((y-1)/3^a)

abbrev hits (n a c y : Nat) : Prop :=
  odds n c = a ∧ (y-1) % 3^a = terminal n c - 1

private theorem peel (u R k : Nat) (lo : 0 < u) (hi : u ≤ R) :
    (u+R*k-1) % R = u-1 ∧ (u+R*k-1) / R = k := by
  have lt : u-1 < R := by omega
  rw [show u+R*k-1 = u-1+R*k by omega, Nat.add_mul_mod_self_left,
      Nat.mod_eq_of_lt lt, Nat.add_mul_div_left _ _ (by omega : 0 < R),
      Nat.div_eq_of_lt lt]
  simp

theorem source_rep (n a c y : Nat) (lo : 0 < c) (hi : c ≤ 2^n) :
    rep n (source n a c y) = c := by
  unfold rep source
  rw [(peel c _ _ lo hi).1]
  omega

theorem hit_spec (n a c y : Nat) (lo : 0 < c) (hi : c ≤ 2^n) (hy : 0 < y) :
    hits n a c y ↔
    odds n (source n a c y) = a ∧ terminal n (source n a c y) = y := by
  have hx := pos lo n
  have hu := short_target n c lo hi
  unfold source
  rw [(lift_word n c _).1, (lift_word n c _).2]
  constructor
  · rintro ⟨e,r⟩
    rw [e]
    have h := Nat.mod_add_div (y-1) (3^a)
    exact ⟨rfl, by omega⟩
  · rintro ⟨e,r⟩
    refine ⟨e, ?_⟩
    rw [← r, ← e]
    exact (peel _ _ _ hx hu).1

/-- Every positive input in the specified slice is represented once.
    'source_rep' proves injectivity on the representatives. -/
theorem recover {x y : Nat} (n a : Nat) (hx : 0 < x)
    (ha : odds n x = a) (ht : terminal n x = y) :
    0 < rep n x ∧ rep n x ≤ 2^n ∧ hits n a (rep n x) y ∧
      source n a (rep n x) y = x := by
  let c := rep n x
  let k := (x-1) / 2^n
  have lo : 0 < c := by unfold c rep; omega
  have hi : c ≤ 2^n := by
    have := Nat.mod_lt (x-1) (Nat.two_pow_pos n)
    unfold c rep
    omega
  have xeq : c+2^n*k = x := by
    have := Nat.mod_add_div (x-1) (2^n)
    unfold c rep k
    omega
  have lift := lift_word n c k
  rw [xeq, ha, ht] at lift
  have eq : a = odds n c := lift.1
  have ht' := lift.2
  have hu := short_target n c lo hi
  have hw := peel _ _ k (pos lo n) hu
  refine ⟨lo, hi, ?_, ?_⟩
  · change hits n a c y
    rw [eq, ht']
    exact ⟨rfl, hw.1⟩
  · change source n a c y = x
    unfold source
    rw [eq, ht', hw.2]
    exact xeq

def indicator (x : Nat) : Nat := if x % 3 = 0 then 0 else 1

private theorem pow_two (n : Nat) : 2^n % 3 ≠ 0 := by
  induction n with
  | zero => decide
  | succ n ih => rw [Nat.pow_succ]; omega

private theorem two_units (x d : Nat) (hd : d % 3 ≠ 0) :
    indicator x + indicator (x+d) + indicator (x+d+d) = 2 := by
  unfold indicator
  rw [Nat.add_mod (x+d) d 3, Nat.add_mod x d 3]
  rcases (show x % 3 = 0 ∨ x % 3 = 1 ∨ x % 3 = 2 by omega) with hx|hx|hx <;>
    rcases (show d % 3 = 1 ∨ d % 3 = 2 by omega) with h|h <;> rw [hx,h] <;> decide

private theorem advance (n a c y : Nat) (hy : 0 < y) :
    (hits n a c (y+3^a) ↔ hits n a c y) ∧
    source n a c (y+3^a) = source n a c y + 2^n := by
  have r : 0 < 3^a := Nat.pow_pos (by decide)
  have eq : y+3^a-1 = (y-1)+3^a*1 := by omega
  unfold hits source
  rw [eq, Nat.add_mul_mod_self_left, Nat.add_mul_div_left _ _ r,
      Nat.mul_add (2^n), Nat.mul_one, Nat.add_assoc]
  exact ⟨Iff.rfl, rfl⟩

def one (n a c y : Nat) : Nat := if hits n a c y then 1 else 0

def oneStar (n a c y : Nat) : Nat :=
  if hits n a c y then indicator (source n a c y) else 0

theorem triple_one (n a c y : Nat) (hy : 0 < y) :
    oneStar n a c y + oneStar n a c (y+3^a) + oneStar n a c (y+3^a+3^a)
      = 2 * one n a c y := by
  have h := advance n a c y hy
  have j := advance n a c (y+3^a) (Nat.add_pos_left hy _)
  simp only [one, oneStar, j.1, h.1, j.2, h.2]
  by_cases ok : hits n a c y
  · simp only [if_pos ok, Nat.mul_one]
    exact two_units _ _ (pow_two n)
  · simp [ok]

def sumTo (f : Nat → Nat) : Nat → Nat
  | 0 => 0
  | n+1 => sumTo f n + f (n+1)

def column (n a y : Nat) : Nat := sumTo (fun c => one n a c y) (2^n)

def star (n a y : Nat) : Nat := sumTo (fun c => oneStar n a c y) (2^n)

private theorem triple_sum (n a y : Nat) (hy : 0 < y) (k : Nat) :
    sumTo (fun c => oneStar n a c y) k +
    sumTo (fun c => oneStar n a c (y+3^a)) k +
    sumTo (fun c => oneStar n a c (y+3^a+3^a)) k =
    2 * sumTo (fun c => one n a c y) k := by
  induction k with
  | zero => simp [sumTo]
  | succ k ih =>
    simp only [sumTo]
    have := triple_one n a (k+1) y hy
    omega

/-- Sum over the three lifts to the next ternary digit. -/
theorem triple (n a y : Nat) (hy : 0 < y) :
    star n a y + star n a (y+3^a) + star n a (y+3^a+3^a)
      = 2 * column n a y := triple_sum n a y hy (2^n)

theorem star_le (n a y : Nat) : star n a y ≤ column n a y := by
  unfold star column
  generalize 2^n = k
  induction k with
  | zero => simp [sumTo]
  | succ k ih =>
    simp only [sumTo]
    apply Nat.add_le_add ih
    unfold oneStar one
    split
    · unfold indicator; split <;> decide
    · exact Nat.le_refl _

theorem outside (n a y : Nat) (hy : 0 < y) (hz : y%3 = 0) : star n a y = 0 := by
  suffices aux : ∀ k ≤ 2^n, sumTo (fun c => oneStar n a c y) k = 0 from
    aux (2^n) (Nat.le_refl _)
  intro k
  induction k with
  | zero => intro _; rfl
  | succ k ih =>
    intro h
    rw [sumTo, ih (by omega), Nat.zero_add]
    unfold oneStar
    split
    · rename_i ok
      have e := ((hit_spec n a (k+1) y (by omega) h hy).mp ok).2
      have h0 : source n a (k+1) y % 3 = 0 := by
        apply Classical.byContradiction
        intro hu
        have h1 := unit hu n
        rw [e] at h1
        exact h1 hz
      simp [indicator, h0]
    · rfl

/-- A cap valid only on positive unit targets applies on all positive targets. -/
private theorem everywhere {n a B : Nat}
    (cap : ∀ z, 0 < z → z % 3 ≠ 0 → star n a z ≤ B)
    (y : Nat) (hy : 0 < y) : star n a y ≤ B := by
  by_cases hz : y%3 = 0
  · rw [outside n a y hy hz]; exact Nat.zero_le _
  · exact cap _ hy hz

theorem slice_cap {n a B : Nat}
    (cap : ∀ z, 0 < z → z % 3 ≠ 0 → star n a z ≤ B)
    (y : Nat) (hy : 0 < y) : 2*column n a y ≤ 3*B := by
  have h0 := everywhere cap y hy
  have h1 := everywhere cap (y+3^a) (Nat.add_pos_left hy _)
  have h2 := everywhere cap (y+3^a+3^a) (Nat.add_pos_left (Nat.add_pos_left hy _) _)
  have eq := triple n a y hy
  omega

def through (f : Nat → Nat) : Nat → Nat
  | 0 => f 0
  | j+1 => through f j + f (j+1)

theorem through_le {f g : Nat → Nat} (h : ∀ a, f a ≤ g a) (n : Nat) :
    through f n ≤ through g n := by
  induction n with
  | zero => exact h 0
  | succ n ih => exact Nat.add_le_add ih (h _)

theorem term_le (f : Nat → Nat) (n a : Nat) (ha : a ≤ n) :
    f a ≤ through f n := by
  induction n with
  | zero => rw [show a = 0 by omega]; exact Nat.le_refl _
  | succ n ih =>
    rw [through]
    by_cases eq : a = n+1
    · rw [eq]; omega
    · have := ih (by omega)
      omega

def full (n y : Nat) := through (fun a => column n a y) n
def pruned (n y : Nat) := through (fun a => star n a y) n

theorem pruned_le (n y : Nat) : pruned n y ≤ full n y :=
  through_le (fun a => star_le n a y) n

/-- Comparison sufficient for the upper extremum, with polynomial loss.
    It gives no extrapolation from a maximal column to a minimal one. -/
theorem full_cap {n B : Nat}
    (cap : ∀ z, 0 < z → z % 3 ≠ 0 → pruned n z ≤ B)
    (y : Nat) (hy : 0 < y) : 2*full n y ≤ (n+1)*(3*B) := by
  have hc (a : Nat) (ha : a ≤ n) : 2*column n a y ≤ 3*B := by
    apply slice_cap _ y hy
    intro z hz hu
    exact Nat.le_trans (term_le (fun b => star n b z) n a ha) (cap z hz hu)
  suffices aux : ∀ k ≤ n, 2*through (fun a => column n a y) k ≤ (k+1)*(3*B) from
    aux n (Nat.le_refl _)
  intro k
  induction k with
  | zero =>
    intro h
    rw [through, Nat.one_mul]
    exact hc _ h
  | succ k ih =>
    intro h
    rw [through, Nat.mul_add, Nat.succ_mul (k+1) (3*B)]
    exact Nat.add_le_add (ih (by omega)) (hc _ h)

/-- The ordinary Collatz map counts the division following 3x+1 separately. -/
def ordinary (x : Nat) := if x%2 = 0 then x/2 else 3*x+1

def run : Nat → Nat → Nat
  | 0, x => x
  | m+1, x => ordinary (run m x)

def clock (n x : Nat) := n + odds n x

theorem clock_succ (n x : Nat) :
    clock (n+1) x = clock n x + 1 + terminal n x % 2 := by
  simp only [clock, odds]
  omega

theorem collapse (n x : Nat) : run (clock n x) x = terminal n x := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [clock_succ, terminal]
    by_cases even : terminal n x % 2 = 0
    · rw [even, Nat.add_zero, run, ih]
      simp only [ordinary, step, even, if_true]
    · have odd : terminal n x % 2 = 1 := by omega
      have next : (3*terminal n x+1)%2 = 0 := by omega
      rw [odd, run, run, ih]
      simp only [ordinary, step, if_neg even, if_pos next]

def covers (m n x : Nat) :=
  clock n x = m ∨ (clock n x + 1 = m ∧ terminal n x % 2 = 1)

theorem clock_cover (m x : Nat) : ∃ n, covers m n x := by
  induction m with
  | zero => exact ⟨0, Or.inl rfl⟩
  | succ m ih =>
    obtain ⟨n, hn⟩ := ih
    rcases hn with e | ⟨e, odd⟩
    · by_cases even : terminal n x % 2 = 0
      · exact ⟨n+1, Or.inl (by rw [clock_succ, e, even, Nat.add_zero])⟩
      · exact ⟨n, Or.inr ⟨by omega, by omega⟩⟩
    · exact ⟨n+1, Or.inl (by rw [clock_succ, e, odd])⟩

theorem clock_unique {m n k x : Nat} (hn : covers m n x) (hk : covers m k x) :
    n = k := by
  have le (a b : Nat) (h : a ≤ b) : clock a x ≤ clock b x := by
    induction b with
    | zero =>
      rw [show a = 0 by omega]
      exact Nat.le_refl _
    | succ b ih =>
      by_cases e : a = b+1
      · rw [e]; exact Nat.le_refl _
      · have := ih (by omega)
        rw [clock_succ]
        omega
  have bounds (a : Nat) (h : covers m a x) :
      clock a x ≤ m ∧ m < clock (a+1) x := by
    rw [clock_succ]
    unfold covers at h
    omega
  have := bounds n hn
  have h := bounds k hk
  by_cases hlt : n < k
  · have := le (n+1) k hlt
    omega
  by_cases hgt : k < n
  · have := le (k+1) n hgt
    omega
  omega

/-- Includes an ordinary trajectory ending immediately after the last odd input. -/
theorem exact_time (m x y : Nat) : run m x = y ↔
    ∃ n, (clock n x = m ∧ terminal n x = y) ∨
      (clock n x+1 = m ∧ terminal n x % 2 = 1 ∧ 3*terminal n x+1 = y) := by
  have last (n : Nat) (h : terminal n x % 2 = 1) :
      run (clock n x+1) x = 3*terminal n x+1 := by
    rw [run, collapse]
    simp [ordinary, h]
  constructor
  · intro h
    obtain ⟨n,e⟩ := clock_cover m x
    rcases e with e | ⟨e,o⟩
    · exact ⟨n, Or.inl ⟨e, by rw [← collapse, e, h]⟩⟩
    · exact ⟨n, Or.inr ⟨e, o, by rw [← last n o, e, h]⟩⟩
  · rintro ⟨n,⟨e,h⟩|⟨e,o,h⟩⟩
    · rw [← e, collapse, h]
    · rw [← e, last n o, h]

/-- One positive inverse at each unit residue modulo 729. Zero marks nonunits.
    Witnesses only. The kernel checks the table against the forward functions. -/
private def blocks5 : List Nat :=
  [
    0, 16, 32, 0, 224, 296, 0, 458, 448, 0, 592, 688, 0, 784, 916, 0, 1069, 1040, 0, 1256, 1184, 0, 1418, 1538, 0, 1681, 1568,
    0, 1832, 1888, 0, 2056, 2138, 0, 2284, 2308, 0, 2440, 2512, 0, 2600, 2740, 0, 2884, 2836, 0, 3076, 3088, 0, 3248, 3361, 0, 3500, 3464,
    0, 3674, 3664, 0, 3884, 3944, 0, 4100, 4112, 0, 4276, 4328, 0, 4448, 4568, 0, 4706, 4640, 0, 4898, 4880, 0, 5024, 5176, 0, 5321, 5200,
    0, 5480, 5512, 0, 5701, 5768, 0, 5923, 5920, 0, 6016, 6152, 0, 6208, 6368, 0, 6530, 6496, 0, 6721, 6688, 0, 6848, 7000, 0, 7141, 6976,
    0, 7304, 7348, 0, 7522, 7600, 0, 7745, 7768, 0, 7888, 7976, 0, 7936, 8200, 0, 8336, 8272, 0, 8536, 8552, 0, 8714, 8816, 0, 8962, 8896,
    0, 9136, 9088, 0, 9346, 9412, 0, 9560, 9568, 0, 9736, 9796, 0, 9925, 10028, 0, 10160, 10048, 0, 10352, 10304, 0, 10516, 10642, 0, 10780, 10496,
    0, 10948, 10960, 0, 11152, 11200, 0, 11380, 11402, 0, 11536, 11618, 0, 11648, 11845, 0, 11992, 11968, 0, 12176, 12032, 0, 12320, 12460, 0, 12602, 12416,
    0, 12736, 12808, 0, 12976, 13060, 0, 13207, 13232, 0, 13352, 13442, 0, 13472, 13666, 0, 13792, 13696, 0, 14000, 14020, 0, 14176, 14282, 0, 14422, 14368,
    0, 14596, 14608, 0, 14809, 14864, 0, 15025, 15044, 0, 15200, 15248, 0, 15376, 15490, 0, 15626, 15488, 0, 15818, 15776, 0, 15952, 16100, 0, 16243, 15872,
    0, 16400, 16424, 0, 16616, 16672, 0, 16840, 16832, 0, 16960, 17072, 0, 17168, 17296, 0, 17452, 17428, 0, 17632, 17536, 0, 17800, 17923, 0, 18065, 17960,
    0, 18208, 18272, 0, 18440, 18520, 0, 18668, 18692, 0, 18824, 18880, 0, 18976, 19120, 0, 19268, 19216, 0, 19460, 19472, 0, 19636, 19745, 0, 19885, 19850,
    0, 20056, 20032, 0, 20269, 20320, 0, 20485, 20500, 0, 20656, 20704, 0, 20840, 20953, 0, 21091, 21032, 0, 21283, 21268, 0, 21376, 21560, 0, 21707, 21568,
    0, 21856, 21896, 0, 22084, 22154, 0, 22306, 22304, 0, 22400, 22538, 0, 22592, 22760, 0, 22915, 22880, 0, 23105, 23072, 0, 23248, 23384, 0, 23524, 23296,
    0, 23690, 23728, 0, 23906, 23984, 0, 24130, 24152, 0, 24256, 24352, 0, 24320, 24584, 0, 24724, 24640, 0, 24920, 24928, 0, 25096, 25204, 0, 25345, 25280,
    0, 25520, 25472, 0, 25730, 25796, 0, 25946, 25952, 0, 26120, 26180, 0, 26308, 26413, 0, 26548, 26368, 0, 26740, 26704, 0, 26896, 27025, 0, 27164, 26944,
    0, 27332, 27328, 0, 27536, 27584, 0, 27760, 27784, 0, 27920, 28000, 0, 28064, 28228, 0, 28376, 28352, 0, 28564, 28480, 0, 28712, 28844, 0, 28984, 28832,
    0, 29120, 29192, 0, 29360, 29444, 0, 29590, 29617, 0, 29728, 29827, 0, 29824, 30050, 0, 30176, 30080, 0, 30385, 30400, 0, 30560, 30664, 0, 30806, 30752,
    0, 30980, 30992, 0, 31192, 31252, 0, 31409, 31429, 0, 31586, 31636, 0, 31760, 31874, 0, 32008, 31904, 0, 32200, 32128, 0, 32320, 32485, 0, 32626, 32384,
    0, 32788, 32800, 0, 32992, 33056, 0, 33224, 33232, 0, 33344, 33460, 0, 33556, 33680, 0, 33836, 33808, 0, 34016, 33920, 0, 34184, 34306, 0, 34450, 34336,
    0, 34592, 34658, 0, 34826, 34904, 0, 35053, 35077, 0, 35210, 35264, 0, 35360, 35504, 0, 35653, 35600, 0, 35845, 35860, 0, 36016, 36130, 0, 36268, 36232,
    0, 36440, 36416, 0, 36652, 36704, 0, 36868, 36880, 0, 37040, 37088, 0, 37216, 37336, 0, 37474, 37408, 0, 37666, 37648, 0, 37760, 37946, 0, 38089, 37952,
    0, 38240, 38282, 0, 38468, 38536, 0, 38690, 38696, 0, 38816, 38920, 0, 38992, 39136, 0, 39298, 39272, 0, 39490, 39464, 0, 39616, 39769, 0, 39908, 39680,
    0, 40072, 40112, 0, 40291, 40369, 0, 40513, 40538, 0, 40640, 40736, 0, 40768, 40970, 0, 41104, 41024, 0, 41306, 41312, 0, 41480, 41584, 0, 41729, 41680,
    0, 41905, 41888, 0, 42115, 42181, 0, 42328, 42344, 0, 42506, 42565, 0, 42692, 42796, 0, 42928, 42752, 0, 43120, 43072, 0, 43280, 43409, 0, 43549, 43264,
    0, 43717, 43712, 0, 43924, 43984, 0, 44144, 44168, 0, 44308, 44384, 0, 44416, 44612, 0, 44761, 44740, 0, 44944, 44800, 0, 45088, 45229, 0, 45368, 45184,
    0, 45520, 45578, 0, 45748, 45829, 0, 45974, 46000, 0, 46112, 46210, 0, 46208, 46435, 0, 46568, 46496, 0, 46768, 46784, 0, 46946, 47048, 0, 47191, 47144,
    0, 47365, 47380, 0, 47576, 47632, 0, 47794, 47812, 0, 47968, 48016, 0, 48148, 48259, 0, 48392, 48256, 0, 48584, 48512, 0, 48704, 48868, 0, 49010, 48640 ]

private def good (z x : Nat) : Prop :=
  z%3 = 0 ∨ (0 < x ∧ x%3 ≠ 0 ∧ odds 14 x = 5 ∧ terminal 14 x = z)

private instance (z x : Nat) : Decidable (good z x) := by
  unfold good
  infer_instance

private def checkBlocks : Nat → List Nat → Bool
  | i, [] => decide (i = 729)
  | i, x::xs => decide (good i x) && checkBlocks (i+1) xs

set_option maxRecDepth 16000 in
set_option maxHeartbeats 2000000 in
private theorem checked : checkBlocks 0 blocks5 = true := by decide +kernel

private theorem exists_good (z : Nat) (hz : z < 729) (i : Nat) (xs : List Nat)
    (h : checkBlocks i xs = true) (lt : i ≤ z) : ∃ x, good z x := by
  induction xs generalizing i with
  | nil =>
    simp only [checkBlocks, decide_eq_true_eq] at h
    omega
  | cons x xs ih =>
    simp only [checkBlocks, Bool.and_eq_true, decide_eq_true_eq] at h
    by_cases e : i = z
    · subst i; exact ⟨x, h.1⟩
    · exact ih (i+1) h.2 (by omega)

/-- Five odd steps can be realized in exactly 14 shortcut steps at every
    positive unit target, with an input that is also a unit. -/
theorem padding5 (y : Nat) (hy : y % 3 ≠ 0) :
    ∃ x, 0 < x ∧ x%3 ≠ 0 ∧ odds 14 x = 5 ∧ terminal 14 x = y := by
  have eq := Nat.mod_add_div y 729
  obtain ⟨x, h⟩ := exists_good (y % 729) (Nat.mod_lt _ (by decide)) 0
    blocks5 checked (Nat.zero_le _)
  rcases h with hz | ⟨lo, unitx, hx, target⟩
  · omega
  · have lift := lift_word 14 x (3*(y/729))
    refine ⟨x + 2^14*(3*(y/729)), by omega, by omega, lift.1.trans hx, ?_⟩
    rw [lift.2, target, hx]
    omega

def realized (n a y : Nat) : Prop :=
  ∃ x, 0 < x ∧ x%3 ≠ 0 ∧ odds n x = a ∧ terminal n x = y

private theorem padding1 (y : Nat) (hy : y%3 ≠ 0) : realized 4 1 y := by
  have mod9 : ∀ z : Fin 9, z.val % 3 ≠ 0 →
      let x := [0,4,8,0,20,26,0,37,40][z.val]?.getD 0
      0 < x ∧ x%3 ≠ 0 ∧ odds 4 x = 1 ∧ terminal 4 x = z.val := by
    decide +kernel
  have eq := Nat.mod_add_div y 9
  let x := [0,4,8,0,20,26,0,37,40][y%9]?.getD 0
  have h : 0 < x ∧ x%3 ≠ 0 ∧ odds 4 x = 1 ∧ terminal 4 x = y%9 :=
    mod9 ⟨y%9, Nat.mod_lt _ (by decide)⟩ (show y%9%3 ≠ 0 by omega)
  rcases h with ⟨lo,unitx,hx,ht⟩
  have lift := lift_word 4 x (3*(y/9))
  refine ⟨x+2^4*(3*(y/9)), by omega, by omega, lift.1.trans hx, ?_⟩
  rw [lift.2, ht, hx]
  omega

theorem concatenate (m n x : Nat) :
    terminal (m+n) x = terminal n (terminal m x) ∧
    odds (m+n) x = odds m x + odds n (terminal m x) := by
  induction n with
  | zero => simp [terminal, odds]
  | succ n ih =>
    rw [← Nat.add_assoc m n 1]
    simp only [terminal, odds, ih.1, ih.2, Nat.add_assoc, and_self]

private theorem add_front {n a y m b : Nat} (p : realized n a y)
    (front : ∀ z, z%3 ≠ 0 → realized m b z) : realized (m+n) (b+a) y := by
  obtain ⟨z,_,unitz,oa,tz⟩ := p
  obtain ⟨x,posx,unitx,ob,tx⟩ := front z unitz
  have h := concatenate m n x
  rw [tx, tz, oa, ob] at h
  exact ⟨x,posx,unitx,h.2,h.1⟩

private theorem evens (n y : Nat) (hy : y%3 ≠ 0) : realized n 0 y := by
  induction n with
  | zero => exact ⟨y, by omega, hy, rfl, rfl⟩
  | succ n ih =>
    rw [Nat.add_comm n 1]
    apply add_front ih (m := 1) (b := 0)
    intro z hz
    refine ⟨2*z, by omega, by omega, ?_, ?_⟩
    · simp [odds, terminal]
    · simp [terminal, step]

def budget (a : Nat) := 14*(a/5)+4*(a%5)

theorem padding_budget (a : Nat) (y : Nat) (hy : y%3 ≠ 0) :
    realized (budget a) a y := by
  induction a using Nat.strongRecOn with
  | ind a ih =>
    by_cases e : a = 0
    · subst a
      exact evens _ _ hy
    by_cases small : a < 5
    · have v := add_front (ih (a-1) (by omega)) padding1
      rw [show 4+budget (a-1) = budget a by unfold budget; omega,
          show 1+(a-1) = a by omega] at v
      exact v
    · have v := add_front (ih (a-5) (by omega)) (m := 14) (b := 5) padding5
      rw [show 14+budget (a-5) = budget a by unfold budget; omega,
          show 5+(a-5) = a by omega] at v
      exact v

/-- A uniform exact-time padding lemma. The overhead over (14/5)*a
    is at most 24/5, irrespective of the target. -/
theorem padding (a n y : Nat) (hy : y%3 ≠ 0) (cost : 14*a+24 ≤ 5*n) :
    realized n a y := by
  have ok : budget a ≤ n := by unfold budget; omega
  have v := add_front (padding_budget a y hy) (evens (n-budget a))
  rw [Nat.sub_add_cancel ok, Nat.zero_add] at v
  exact v

/-! A separate, exact 3x+7237 control. The kernel evaluates the two full
    examples. Neither the 29^8 count nor the asymptotic estimates are assumed. -/
def altStep (x : Nat) := if x%2 = 0 then x/2 else (3*x+7237)/2

def altRun : Nat → Nat → Nat
  | 0, x => x
  | k+1, x => altRun k (altStep x)

def altCount : Nat → Nat → Nat → Nat
  | 0, _, a => a
  | k+1, x, a => altCount k (altStep x) (a+x%2)

def startsAlt : Nat → Nat → Nat → Bool
  | 0, _, _ => true
  | k+1, x, bit => (x%2 == bit) && startsAlt k (altStep x) (1-bit)

/-- Check times 1 through k for a strict lower bound and an excluded point,
    and the exact return at time k+1. Start this test at the first successor. -/
def orbitTest (z m bad : Nat) : Nat → Nat → Bool
  | 0, u => u == z
  | k+1, u => decide (z < u) && decide (u ≤ m) && (u != bad) &&
      orbitTest z m bad k (altStep u)

def witness (x z m y k : Nat) : Prop :=
  2^180 ≤ x ∧ x < 2^181 ∧ x%3 = 1 ∧ startsAlt 10 x 1 = true ∧
  altCount 249 x 0 = 51 ∧ altRun 248 x = 2*y ∧ altRun 249 x = y ∧
  altStep z = y ∧ z ≠ 2*y ∧ orbitTest z m (2*y) k y = true ∧
  3^51*x ≤ 2^249*y ∧ (2^249*y-3^51*x)*2^24 ≤ 2^249*y

instance (x z m y k : Nat) : Decidable (witness x z m y k) := by
  unfold witness
  infer_instance

def inputA := 1598651183708116333143223461108201979309758790805887045
def inputB := 1594870873498301151675750082397920730341001656958746693

set_option maxRecDepth 12000 in
set_option maxHeartbeats 2200000 in
theorem witness_A : witness inputA 125 2649968 3806 867 := by decide +kernel

set_option maxRecDepth 12000 in
set_option maxHeartbeats 2200000 in
theorem witness_B : witness inputB 119 3977144 3797 803 := by decide +kernel

private theorem orbit_range {z m bad : Nat} (k u : Nat)
    (h : orbitTest z m bad k u = true) :
    altRun k u = z ∧ ∀ i, i < k →
      z < altRun i u ∧ altRun i u ≤ m ∧ altRun i u ≠ bad := by
  induction k generalizing u with
  | zero =>
    simp [orbitTest] at h
    exact ⟨h, fun i lt => by omega⟩
  | succ k ih =>
    simp [orbitTest] at h
    obtain ⟨endpt,rest⟩ := ih _ h.2
    refine ⟨endpt, ?_⟩
    intro i hi
    cases i with
    | zero => exact ⟨h.1.1.1, h.1.1.2, h.1.2⟩
    | succ i => exact rest i (by omega)

private theorem alt_add (a b x : Nat) :
    altRun (a+b) x = altRun b (altRun a x) := by
  induction a generalizing x with
  | zero => simp [altRun]
  | succ a ih =>
    rw [Nat.succ_add]
    exact ih (altStep x)

private theorem orbit_all {x z m y k : Nat} (h : witness x z m y k) (j : Nat) :
    z ≤ altRun j z ∧ altRun j z ≠ 2*y := by
  rcases h with ⟨_,_,_,_,_,_,_,first,neq,loop,_⟩
  obtain ⟨last,vals⟩ := orbit_range k y loop
  induction j using Nat.strongRecOn with
  | ind j ih =>
    by_cases lt : j < k+1
    · cases j with
      | zero => exact ⟨Nat.le_refl _,neq⟩
      | succ i =>
        rw [altRun, first]
        exact ⟨Nat.le_of_lt (vals i (by omega)).1,(vals i (by omega)).2.2⟩
    · have eq : altRun (k+1) z = z := by rw [altRun, first, last]
      have t : altRun j z = altRun (j-(k+1)) z := by
        calc
          _ = altRun (k+1+(j-(k+1))) z := by rw [Nat.add_sub_of_le (by omega : k+1 ≤ j)]
          _ = _ := by rw [alt_add, eq]
      rw [t]
      exact ih _ (by omega)

def firstAtTime (n x z : Nat) : Prop :=
  (∃ j, altRun n x = altRun j z) ∧
    ∀ i, i < n → ∀ j, altRun i x ≠ altRun j z

theorem transfer_entry {r z m y k x n : Nat} (h : witness r z m y k)
    (prev : altRun n x = 2*y) (hit : altRun (n+1) x = y) :
    firstAtTime (n+1) x z := by
  have avoid := orbit_all h
  rcases h with ⟨_,_,_,_,_,_,_,first,_⟩
  refine ⟨⟨1, hit.trans first.symm⟩, ?_⟩
  intro i hi j same
  have back : altRun (j+(n-i)) z = 2*y := by
    rw [alt_add, ← same, ← alt_add, Nat.add_sub_of_le (by omega : i ≤ n)]
    exact prev
  exact (avoid _).2 back

abbrev firstAt (x z : Nat) := firstAtTime 249 x z

theorem witness_first {x z m y k : Nat} (h : witness x z m y k) : firstAt x z :=
  transfer_entry (n := 248) h h.2.2.2.2.2.1 h.2.2.2.2.2.2.1

theorem two_first_entries : firstAt inputA 125 ∧ firstAt inputB 119 :=
  ⟨witness_first witness_A,witness_first witness_B⟩

set_option maxRecDepth 12000 in
/-- The two cycles are disjoint. The first never visits 119. -/
theorem separate_cycles (i j : Nat) : altRun i 125 ≠ altRun j 119 := by
  have pre : ∀ t, 125 ≤ altRun t 125 := fun t => (orbit_all witness_A t).1
  have ret : altRun 804 119 = 119 := by decide +kernel
  have times (n : Nat) : altRun (n*804) 119 = 119 := by
    induction n with
    | zero => simp only [Nat.zero_mul, altRun]
    | succ n ih => rw [Nat.succ_mul, alt_add, ih, ret]
  intro eq
  have ly : j ≤ j*804 := by omega
  have lt := pre (i+(j*804-j))
  rw [alt_add, eq, ← alt_add, Nat.add_sub_of_le ly, times] at lt
  omega

/-- Entry certificates for the two nearby, 279-bit roots of the backward construction. -/
def narrowA : Nat := 756552049220702817474819503447803380779839426511010039363794433176036480071832370688
def narrowB : Nat := narrowA - 363

def closePair (x y : Nat) : Prop :=
  y + 363 = x ∧ 2^278 ≤ y ∧ x < 2^279 ∧ 2^269*(x-y) < y ∧
  x%3 = 1 ∧ y%3 = 1 ∧
  altCount 430 x 0 = 103 ∧ altCount 430 y 0 = 103 ∧
  altRun 429 x = 2*3806 ∧ altRun 430 x = 3806 ∧
  altRun 429 y = 2*3797 ∧ altRun 430 y = 3797

instance (x y : Nat) : Decidable (closePair x y) := by
  unfold closePair
  infer_instance

set_option maxRecDepth 16000 in
set_option maxHeartbeats 2500000 in
theorem adjacent_roots : closePair narrowA narrowB := by decide +kernel

theorem common_clock :
    firstAtTime 430 narrowA 125 ∧ firstAtTime 430 narrowB 119 := by
  rcases adjacent_roots with ⟨_,_,_,_,_,_,_,_,p,h,q,t⟩
  exact ⟨transfer_entry (n := 429) witness_A p h,
    transfer_entry (n := 429) witness_B q t⟩

/-- At an entry from outside the cycle the two predecessors are distinct.
    The finite-radius hypothesis is an explicit premise. -/
theorem entry_size {u v y : Nat} (hu : 2^53 < u) (hv : 2^53 < v) (diff : u ≠ v)
    (h : step u = y) (g : step v = y) : 3*2^52 < y := by
  unfold step at h g
  split at h <;> split at g <;> omega

theorem forward_floor (n x : Nat) :
    3^(odds n x) * x ≤ 2^n * terminal n x := by
  induction n with
  | zero => simp [odds, terminal]
  | succ n ih =>
    have h : 3^(terminal n x % 2) * terminal n x ≤ 2 * step (terminal n x) := by
      unfold step
      split
      · rename_i he
        rw [he, Nat.pow_zero]
        omega
      · have ho : terminal n x % 2 = 1 := by omega
        rw [ho, Nat.pow_one]
        omega
    rw [odds, terminal, Nat.pow_add, Nat.pow_succ]
    calc
      _ = 3^(terminal n x % 2) * (3^(odds n x)*x) := by ac_rfl
      _ ≤ 3^(terminal n x % 2) * (2^n * terminal n x) := Nat.mul_le_mul_left _ ih
      _ = 2^n * (3^(terminal n x % 2) * terminal n x) := by ac_rfl
      _ ≤ 2^n * (2 * step (terminal n x)) := Nat.mul_le_mul_left _ h
      _ = _ := by ac_rfl

/-- The real correction is supplied separately. No assumption about
    independence or about the existence of another cycle. -/
theorem clock_separation {x z u v y n m : Nat}
    (posX : 0 < x) (close : 8*z ≤ 9*x) (main : terminal n x = 2)
    (hu : 2^53 < u) (hv : 2^53 < v) (diff : u ≠ v)
    (h : step u = y) (g : step v = y)
    (bound : 47 * 2^m * y ≤ 50 * 3^(odds m z) * z) :
    (n ≤ m → odds n x + 34 ≤ odds m z) ∧ (odds m z ≤ odds n x → m + 53 ≤ n) := by
  have fy := Nat.le_of_lt (entry_size hu hv diff h g)
  have fx := forward_floor n x
  rw [main] at fx
  have cmp : (8 * 47 * (3*2^52)) * (3^(odds n x) * 2^m) ≤
      900 * (3^(odds m z) * 2^n) := by
    apply Nat.le_of_mul_le_mul_right _ posX
    calc
      _ = (8 * (3^(odds n x)*x)) * (47*2^m*(3*2^52)) := by ac_rfl
      _ ≤ (8 * (2^n*2)) * (50*3^(odds m z)*z) :=
        Nat.mul_le_mul (Nat.mul_le_mul_left _ fx)
          (Nat.le_trans (Nat.mul_le_mul_left _ fy) bound)
      _ = (2^n * 2 * (50*3^(odds m z))) * (8*z) := by ac_rfl
      _ ≤ (2^n * 2 * (50*3^(odds m z))) * (9*x) := Nat.mul_le_mul_left _ close
      _ = _ := by rw [show (900 : Nat) = 2*50*9 by decide]; ac_rfl
  have nz : 0 < 3^(odds n x) * 2^m :=
    Nat.mul_pos (Nat.pow_pos (by decide)) (Nat.pow_pos (by decide))
  constructor
  · intro tm
    by_cases ok : odds n x + 34 ≤ odds m z
    · exact ok
    have a := Nat.pow_le_pow_right (n := 3) (by decide)
      (show odds m z ≤ odds n x + 33 by omega)
    rw [Nat.pow_add] at a
    have c : 8 * 47 * (3*2^52) ≤ 900 * 3^33 := by
      apply Nat.le_of_mul_le_mul_right _ nz
      exact Nat.le_trans cmp (calc
        _ ≤ 900 * (3^(odds n x)*3^33 * 2^m) :=
          Nat.mul_le_mul_left 900 (Nat.mul_le_mul a (Nat.pow_le_pow_right (by decide) tm))
        _ = _ := by ac_rfl)
    exact False.elim ((by decide : ¬8 * 47 * (3*2^52) ≤ 900 * 3^33) c)
  · intro odd
    by_cases ok : m + 53 ≤ n
    · exact ok
    have a := Nat.pow_le_pow_right (n := 2) (by decide) (show n ≤ m + 52 by omega)
    rw [Nat.pow_add] at a
    have c : 8 * 47 * (3*2^52) ≤ 900 * 2^52 := by
      apply Nat.le_of_mul_le_mul_right _ nz
      exact Nat.le_trans cmp (calc
        _ ≤ 900 * (3^(odds n x) * (2^m*2^52)) :=
          Nat.mul_le_mul_left 900 (Nat.mul_le_mul (Nat.pow_le_pow_right (by decide) odd) a)
        _ = _ := by ac_rfl)
    exact False.elim ((by decide : ¬8 * 47 * (3*2^52) ≤ 900 * 2^52) c)

#print axioms entry_size
#print axioms forward_floor
#print axioms clock_separation

#print axioms adjacent_roots
#print axioms transfer_entry
#print axioms common_clock

#print axioms two_first_entries
#print axioms separate_cycles
#print axioms witness_A
#print axioms witness_B
#print axioms padding
#print axioms concatenate
#print axioms padding5

#print axioms collapse
#print axioms clock_cover
#print axioms clock_unique
#print axioms exact_time
#print axioms word_unique
#print axioms same_bits
#print axioms lift_word
#print axioms short_target
#print axioms source_rep
#print axioms hit_spec
#print axioms recover
#print axioms triple
#print axioms outside
#print axioms pruned_le
#print axioms full_cap
end InverseTree
