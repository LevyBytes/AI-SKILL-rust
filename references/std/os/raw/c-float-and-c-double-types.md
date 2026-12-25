# `std::os::raw`: `c_float` and `c_double`

## `c_float` type alias

```rust
pub type c_float = c_float;
```

`std::os::raw::c_float`. Stable since 1.1.0. Available with `cfg(true)`.

Equivalent to C's `float` type.

This type will almost always be [`f32`](../../../core/primitive-types/float-types/f32-type.md), which is guaranteed to be an [IEEE 754 single-precision float](https://en.wikipedia.org/wiki/IEEE_754) in Rust. That said, the standard technically only guarantees that it be a floating-point number, and it may have less precision than `f32` or not follow the IEEE-754 standard at all.

## `c_double` type alias

```rust
pub type c_double = c_double;
```

`std::os::raw::c_double`. Stable since 1.1.0. Available with `cfg(true)`.

Equivalent to C's `double` type.

This type will almost always be [`f64`](../../../core/primitive-types/float-types/f64-type.md), which is guaranteed to be an [IEEE 754 double-precision float](https://en.wikipedia.org/wiki/IEEE_754) in Rust. That said, the standard technically only guarantees that it be a floating-point number with at least the precision of a `float`; some 16-bit systems use [`f32`](../../../core/primitive-types/float-types/f32-type.md), for example. Esoteric systems could use something entirely different from the IEEE-754 standard.

Source: [`raw`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/raw/mod.rs#L17).
