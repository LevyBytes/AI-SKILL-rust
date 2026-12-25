# `StdFloat`: `mul_add`, `sqrt`, `sin` and `cos`

## `mul_add`

```rust
#[must_use = "method returns a new vector and does not mutate the original value"]
fn mul_add(self, a: Self, b: Self) -> Self
```

Provided. Nightly-only: `portable_simd`.

Elementwise fused multiply-add. Computes `(self * a) + b` with only one rounding error,
yielding a more accurate result than an unfused multiply-add.

Using `mul_add` *may* be more performant than an unfused multiply-add if the target
architecture has a dedicated `fma` CPU instruction.  However, this is not always
true, and will be heavily dependent on designing algorithms with specific target
hardware in mind.

## `sqrt`

```rust
#[must_use = "method returns a new vector and does not mutate the original value"]
fn sqrt(self) -> Self
```

Provided. Nightly-only: `portable_simd`.

Produces a vector where every element has the square root value
of the equivalently-indexed element in `self`

## `sin`

```rust
#[must_use = "method returns a new vector and does not mutate the original value"]
fn sin(self) -> Self
```

Provided. Nightly-only: `portable_simd`.

Produces a vector where every element has the sine of the value
in the equivalently-indexed element in `self`.

## `cos`

```rust
#[must_use = "method returns a new vector and does not mutate the original value"]
fn cos(self) -> Self
```

Provided. Nightly-only: `portable_simd`.

Produces a vector where every element has the cosine of the value
in the equivalently-indexed element in `self`.

Source: [`std_float`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/std_float/src/lib.rs#L46).
