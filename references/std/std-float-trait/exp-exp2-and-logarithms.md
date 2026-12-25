# `StdFloat`: `exp`, `exp2`, `ln`, `log`, `log2` and `log10`

## `exp`

```rust
#[must_use = "method returns a new vector and does not mutate the original value"]
fn exp(self) -> Self
```

Provided. Nightly-only: `portable_simd`.

Produces a vector where every element has the exponential (base e) of the value
in the equivalently-indexed element in `self`.

## `exp2`

```rust
#[must_use = "method returns a new vector and does not mutate the original value"]
fn exp2(self) -> Self
```

Provided. Nightly-only: `portable_simd`.

Produces a vector where every element has the exponential (base 2) of the value
in the equivalently-indexed element in `self`.

## `ln`

```rust
#[must_use = "method returns a new vector and does not mutate the original value"]
fn ln(self) -> Self
```

Provided. Nightly-only: `portable_simd`.

Produces a vector where every element has the natural logarithm of the value
in the equivalently-indexed element in `self`.

## `log`

```rust
#[must_use = "method returns a new vector and does not mutate the original value"]
fn log(self, base: Self) -> Self
```

Provided. Nightly-only: `portable_simd`.

Produces a vector where every element has the logarithm with respect to an arbitrary
in the equivalently-indexed elements in `self` and `base`.

## `log2`

```rust
#[must_use = "method returns a new vector and does not mutate the original value"]
fn log2(self) -> Self
```

Provided. Nightly-only: `portable_simd`.

Produces a vector where every element has the base-2 logarithm of the value
in the equivalently-indexed element in `self`.

## `log10`

```rust
#[must_use = "method returns a new vector and does not mutate the original value"]
fn log10(self) -> Self
```

Provided. Nightly-only: `portable_simd`.

Produces a vector where every element has the base-10 logarithm of the value
in the equivalently-indexed element in `self`.

Source: [`std_float`](https://github.com/rust-lang/rust/blob/1.100.1/library/portable-simd/crates/std_float/src/lib.rs#L78).
