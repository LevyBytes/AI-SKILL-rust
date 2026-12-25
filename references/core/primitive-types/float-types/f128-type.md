# Primitive type `f128`: a 128-bit float

Primitive type `f128`.

Nightly-only: `f128`.

A 128-bit floating-point type (specifically, the "binary128" type defined in IEEE 754-2008).

This type is very similar to [`f32`](f32-type.md) and [`f64`](f64-type.md), but has increased precision by using twice
as many bits as `f64`. Please see [the documentation for `f32`](f32-type.md) or [Wikipedia on
quad-precision values](https://en.wikipedia.org/wiki/Quadruple-precision_floating-point_format) for more information.

Note that no platforms have hardware support for `f128` without enabling target specific features,
as for all instruction set architectures `f128` is considered an optional feature.  Only Power ISA
("PowerPC") and RISC-V (via the Q extension) specify it, and only certain microarchitectures
actually implement it. For x86-64 and AArch64, ISA support is not even specified, so it will always
be a software implementation significantly slower than `f64`.

_Note: `f128` support is incomplete. Many platforms will not be able to link math functions. On
x86 in particular, these functions do link but their results are always incorrect._

*[See also the `std::f128::consts` module](../../f128-consts/pi-tau-and-fractions-of-pi.md).*

Source: [`primitive_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/primitive_docs.rs#L1391).
