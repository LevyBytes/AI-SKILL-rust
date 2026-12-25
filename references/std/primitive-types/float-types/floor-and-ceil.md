# Float types: `floor` and `ceil`

Written out for `f64`; `f32` reads its own name there. A line that names types limits what follows to them.

## `floor`

```rust
#[must_use = "method returns a new number and does not mutate the original value"]
pub const fn floor(self) -> f64
```

`impl f64`. Stable since 1.0.0; const since 1.90.0.

Returns the largest integer that is less than or equal to `self`.

This function always returns the precise result.

### Examples

```rust
let f = 3.7_f64;
let g = 3.0_f64;
let h = -3.7_f64;

assert_eq!(f.floor(), 3.0);
assert_eq!(g.floor(), 3.0);
assert_eq!(h.floor(), -4.0);
```

## `ceil`

```rust
#[must_use = "method returns a new number and does not mutate the original value"]
pub const fn ceil(self) -> f64
```

`impl f64`. Stable since 1.0.0; const since 1.90.0.

Returns the smallest integer that is greater than or equal to `self`.

This function always returns the precise result.

### Examples

```rust
let f = 3.01_f64;
let g = 4.0_f64;
let h = -3.01_f64;

assert_eq!(f.ceil(), 4.0);
assert_eq!(g.ceil(), 4.0);
assert_eq!(h.ceil(), -3.0);
```

Source: [`f32.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f32.rs#L49), [`f64.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/num/f64.rs#L49).
