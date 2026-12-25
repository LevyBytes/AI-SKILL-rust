# `Simd`: passing it to functions, and `#[inline]`

## ABI "Features"

Due to Rust's safety guarantees, `Simd<T, N>` is currently passed and returned via memory,
not SIMD registers, except as an optimization. Using `#[inline]` on functions that accept
`Simd<T, N>` or return it is recommended, at the cost of code generation time, as
inlining SIMD-using functions can omit a large function prolog or epilog and thus
improve both speed and code size. The need for this may be corrected in the future.

Using `#[inline(always)]` still requires additional care.

Source: [`vector.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/core_simd/src/vector.rs#L108).
