# `std::simd::Simd` struct

`std::simd::Simd`, also `core::simd::Simd`.

```rust
#[repr(simd, packed(1))]
pub struct Simd<T, const N: usize>(/* private fields */)
where
    T: SimdElement,;
```

Nightly-only: `portable_simd`.

A SIMD vector with the shape of `[T; N]` but the operations of `T`.

`Simd<T, N>` supports the operators (+, *, etc.) that `T` does in "elementwise" fashion.
These take the element at each index from the left-hand side and right-hand side,
perform the operation, then return the result in the same index in a vector of equal size.
However, `Simd` differs from normal iteration and normal arrays:

- `Simd<T, N>` executes `N` operations in a single step with no `break`s
- `Simd<T, N>` can have an alignment greater than `T`, for better mechanical sympathy

By always imposing these constraints on `Simd`, it is easier to compile elementwise operations
into machine instructions that can themselves be executed in parallel.

```rust
# #![feature(portable_simd)]
# use core::simd::{Simd};
# use core::array;
let a: [i32; 4] = [-2, 0, 2, 4];
let b = [10, 9, 8, 7];
let sum = array::from_fn(|i| a[i] + b[i]);
let prod = array::from_fn(|i| a[i] * b[i]);

// `Simd<T, N>` implements `From<[T; N]>`
let (v, w) = (Simd::from(a), Simd::from(b));
// Which means arrays implement `Into<Simd<T, N>>`.
assert_eq!(v + w, sum.into());
assert_eq!(v * w, prod.into());
```

`Simd` with integer elements treats operators as wrapping, as if `T` was [`Wrapping<T>`](../../num/wrapping-struct/wrapping-struct.md).
Thus, `Simd` does not implement `wrapping_add`, because that is the default behavior.
This means there is no warning on overflows, even in "debug" builds.
For most applications where `Simd` is appropriate, it is "not a bug" to wrap,
and even "debug builds" are unlikely to tolerate the loss of performance.
You may want to consider using explicitly checked arithmetic if such is required.
Division by zero on integers still causes a panic, so
you may want to consider using `f32` or `f64` if that is unacceptable.

Source: [`vector.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/vector.rs#L108).
