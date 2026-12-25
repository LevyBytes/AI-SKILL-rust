# `std::simd::StdFloat` trait

`std::simd::StdFloat`.

```rust
pub trait StdFloat: Sized
```

Nightly-only: `portable_simd`.

This trait provides a possibly-temporary implementation of float functions
that may, in the absence of hardware support, canonicalize to calling an
operating system's `math.h` dynamically-loaded library (also known as a
shared object). As these conditionally require runtime support, they
should only appear in binaries built assuming OS support: `std`.

However, there is no reason SIMD types, in general, need OS support,
as for many architectures an embedded binary may simply configure that
support itself. This means these types must be visible in `core`
but have these functions available in `std`.

[`f32`](../../core/primitive-types/float-types/f32-type.md) and [`f64`](../../core/primitive-types/float-types/f64-type.md) achieve a similar trick by using "lang items", but
due to compiler limitations, it is harder to implement this approach for
abstract data types like [`Simd`](../../core/simd/simd-struct/simd-struct.md). From that need, this trait is born.

It is possible this trait will be replaced in some manner in the future,
when either the compiler or its supporting runtime functions are improved.
For now this trait is available to permit experimentation with SIMD float
operations that may lack hardware support, such as `mul_add`.

Source: [`std_float`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/std_float/src/lib.rs#L36).
