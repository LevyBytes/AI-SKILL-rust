# Float types: `floor` and `ceil`

Written out for `f16`; `f128` reads its own name there. A line that names types limits what follows to them.

## `floor`

```rust
#[must_use = "method returns a new number and does not mutate the original value"]
pub const fn floor(self) -> f16
```

`impl f16`. Nightly-only: `f16`; const is nightly-only: `f16`.

Returns the largest integer less than or equal to `self`.

This function always returns the precise result.

### Examples

For `f16`:

```rust
#![feature(f16)]
# #[cfg(target_has_reliable_f16)] {

let f = 3.7_f16;
let g = 3.0_f16;
let h = -3.7_f16;

assert_eq!(f.floor(), 3.0);
assert_eq!(g.floor(), 3.0);
assert_eq!(h.floor(), -4.0);
# }
```

For `f128`:

```rust
#![feature(f128)]
# #[cfg(any(miri, target_has_reliable_f128_math))] { // Miri uses softfloats, always works

let f = 3.7_f128;
let g = 3.0_f128;
let h = -3.7_f128;

assert_eq!(f.floor(), 3.0);
assert_eq!(g.floor(), 3.0);
assert_eq!(h.floor(), -4.0);
# }
```

## `ceil`

```rust
#[must_use = "method returns a new number and does not mutate the original value"]
pub const fn ceil(self) -> f16
```

`impl f16`. Nightly-only: `f16`; const is nightly-only: `f16`.

Returns the smallest integer greater than or equal to `self`.

This function always returns the precise result.

### Examples

For `f16`:

```rust
#![feature(f16)]
# #[cfg(target_has_reliable_f16)] {

let f = 3.01_f16;
let g = 4.0_f16;

assert_eq!(f.ceil(), 4.0);
assert_eq!(g.ceil(), 4.0);
# }
```

For `f128`:

```rust
#![feature(f128)]
# #[cfg(any(miri, target_has_reliable_f128_math))] { // Miri uses softfloats, always works

let f = 3.01_f128;
let g = 4.0_f128;

assert_eq!(f.ceil(), 4.0);
assert_eq!(g.ceil(), 4.0);
# }
```

Source: [`f16.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f16.rs#L1787), [`f128.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/f128.rs#L1801).
