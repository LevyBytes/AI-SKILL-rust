# `SimdUint`: arithmetic with `wrapping_neg`, `saturating_add`, `saturating_sub` and `abs_diff`

## `wrapping_neg`

```rust
fn wrapping_neg(self) -> Self
```

Required. Nightly-only: `portable_simd`.

Wrapping negation.

Like [`u32::wrapping_neg`](../../../primitive-types/integer-types/arithmetic/saturating-neg-and-wrapping-neg.md), all applications of this function will wrap, with the exception
of `-0`.

## `saturating_add`

```rust
fn saturating_add(self, second: Self) -> Self
```

Required. Nightly-only: `portable_simd`.

Lanewise saturating add.

### Examples

```rust
# #![feature(portable_simd)]
# #[cfg(feature = "as_crate")] use core_simd::simd;
# #[cfg(not(feature = "as_crate"))] use core::simd;
# use simd::prelude::*;
use core::u32::MAX;
let x = Simd::from_array([2, 1, 0, MAX]);
let max = Simd::splat(MAX);
let unsat = x + max;
let sat = x.saturating_add(max);
assert_eq!(unsat, Simd::from_array([1, 0, MAX, MAX - 1]));
assert_eq!(sat, max);
```

## `saturating_sub`

```rust
fn saturating_sub(self, second: Self) -> Self
```

Required. Nightly-only: `portable_simd`.

Lanewise saturating subtract.

### Examples

```rust
# #![feature(portable_simd)]
# #[cfg(feature = "as_crate")] use core_simd::simd;
# #[cfg(not(feature = "as_crate"))] use core::simd;
# use simd::prelude::*;
use core::u32::MAX;
let x = Simd::from_array([2, 1, 0, MAX]);
let max = Simd::splat(MAX);
let unsat = x - max;
let sat = x.saturating_sub(max);
assert_eq!(unsat, Simd::from_array([3, 2, 1, 0]));
assert_eq!(sat, Simd::splat(0));
```

## `abs_diff`

```rust
fn abs_diff(self, second: Self) -> Self
```

Required. Nightly-only: `portable_simd`.

Lanewise absolute difference.
Every element becomes the absolute difference of `self` and `second`.

### Examples

```rust
# #![feature(portable_simd)]
# #[cfg(feature = "as_crate")] use core_simd::simd;
# #[cfg(not(feature = "as_crate"))] use core::simd;
# use simd::prelude::*;
use core::u32::MAX;
let a = Simd::from_array([0, MAX, 100, 20]);
let b = Simd::from_array([MAX, 0, 80, 200]);
assert_eq!(a.abs_diff(b), Simd::from_array([MAX, MAX, 20, 180]));
```

Source: [`uint.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/simd/num/uint.rs#L22).
