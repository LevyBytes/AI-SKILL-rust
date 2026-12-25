# `SimdInt`: `abs` and `saturating_abs`

## `abs`

```rust
fn abs(self) -> Self
```

Required. Nightly-only: `portable_simd`.

Lanewise absolute value, implemented in Rust.
Every element becomes its absolute value.

### Examples

```rust
# #![feature(portable_simd)]
# #[cfg(feature = "as_crate")] use core_simd::simd;
# #[cfg(not(feature = "as_crate"))] use core::simd;
# use simd::prelude::*;
use core::i32::{MIN, MAX};
let xs = Simd::from_array([MIN, MIN + 1, -5, 0]);
assert_eq!(xs.abs(), Simd::from_array([MIN, MAX, 5, 0]));
```

## `saturating_abs`

```rust
fn saturating_abs(self) -> Self
```

Required. Nightly-only: `portable_simd`.

Lanewise saturating absolute value, implemented in Rust.
As abs(), except the MIN value becomes MAX instead of itself.

### Examples

```rust
# #![feature(portable_simd)]
# #[cfg(feature = "as_crate")] use core_simd::simd;
# #[cfg(not(feature = "as_crate"))] use core::simd;
# use simd::prelude::*;
use core::i32::{MIN, MAX};
let xs = Simd::from_array([MIN, -2, 0, 3]);
let unsat = xs.abs();
let sat = xs.saturating_abs();
assert_eq!(unsat, Simd::from_array([MIN, 2, 0, 3]));
assert_eq!(sat, Simd::from_array([MAX, 2, 0, 3]));
```

Source: [`int.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/simd/num/int.rs#L75).
