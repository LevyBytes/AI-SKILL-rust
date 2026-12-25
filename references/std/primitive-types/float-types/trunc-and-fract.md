# Float types: `trunc` and `fract`

Written out for `f64`; `f32` reads its own name there. A line that names types limits what follows to them.

## `trunc`

```rust
#[must_use = "method returns a new number and does not mutate the original value"]
pub const fn trunc(self) -> f64
```

`impl f64`. Stable since 1.0.0; const since 1.90.0.

Returns the integer part of `self`.
This means that non-integer numbers are always truncated towards zero.

This function always returns the precise result.

### Examples

```rust
let f = 3.7_f64;
let g = 3.0_f64;
let h = -3.7_f64;

assert_eq!(f.trunc(), 3.0);
assert_eq!(g.trunc(), 3.0);
assert_eq!(h.trunc(), -3.0);
```

## `fract`

```rust
#[must_use = "method returns a new number and does not mutate the original value"]
pub const fn fract(self) -> f64
```

`impl f64`. Stable since 1.0.0; const since 1.90.0.

Returns the fractional part of `self`.

This function always returns the precise result.

### Examples

For `f32`:

```rust
let x = 3.6_f32;
let y = -3.6_f32;
let abs_difference_x = (x.fract() - 0.6).abs();
let abs_difference_y = (y.fract() - (-0.6)).abs();

assert!(abs_difference_x <= f32::EPSILON);
assert!(abs_difference_y <= f32::EPSILON);
```

For `f64`:

```rust
let x = 3.6_f64;
let y = -3.6_f64;
let abs_difference_x = (x.fract() - 0.6).abs();
let abs_difference_y = (y.fract() - (-0.6)).abs();

assert!(abs_difference_x < 1e-10);
assert!(abs_difference_y < 1e-10);
```

Source: [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f32.rs#L161), [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f64.rs#L161).
