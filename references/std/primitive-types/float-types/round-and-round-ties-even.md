# Float types: `round` and `round_ties_even`

Written out for `f64`; `f32` reads its own name there. A line that names types limits what follows to them.

## `round`

```rust
#[must_use = "method returns a new number and does not mutate the original value"]
pub const fn round(self) -> f64
```

`impl f64`. Stable since 1.0.0; const since 1.90.0.

Returns the nearest integer to `self`. If a value is half-way between two
integers, round away from `0.0`.

This function always returns the precise result.

On most hardware platforms, [`round_ties_even`](#round_ties_even) may execute faster
than `round`. If both rounding methods fit the use case, consider using `round_ties_even`.
Note that the two methods apply different rounding rules to values exactly halfway between
two integers.

### Examples

```rust
let f = 3.3_f64;
let g = -3.3_f64;
let h = -3.7_f64;
let i = 3.5_f64;
let j = 4.5_f64;

assert_eq!(f.round(), 3.0);
assert_eq!(g.round(), -3.0);
assert_eq!(h.round(), -4.0);
assert_eq!(i.round(), 4.0);
assert_eq!(j.round(), 5.0);
```

## `round_ties_even`

```rust
#[must_use = "method returns a new number and does not mutate the original value"]
pub const fn round_ties_even(self) -> f64
```

`impl f64`. Stable since 1.77.0; const since 1.90.0.

Returns the nearest integer to a number. Rounds half-way cases to the number
with an even least significant digit.

This function always returns the precise result.

### Examples

```rust
let f = 3.3_f64;
let g = -3.3_f64;
let h = 3.5_f64;
let i = 4.5_f64;

assert_eq!(f.round_ties_even(), 3.0);
assert_eq!(g.round_ties_even(), -3.0);
assert_eq!(h.round_ties_even(), 4.0);
assert_eq!(i.round_ties_even(), 4.0);
```

Source: [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f32.rs#L108), [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f64.rs#L108).
