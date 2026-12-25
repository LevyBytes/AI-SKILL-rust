# `Literal`: `f32_suffixed`, `f32_unsuffixed`, `f64_suffixed` and `f64_unsuffixed`

## `f32_unsuffixed`

```rust
pub fn f32_unsuffixed(n: f32) -> Literal
```

`impl Literal`. Stable since 1.29.0.

Creates a new unsuffixed floating-point literal.

This constructor is similar to those like `Literal::i8_unsuffixed` where
the float's value is emitted directly into the token but no suffix is
used, so it may be inferred to be a `f64` later in the compiler.
Literals created from negative numbers might not survive roundtrips through
`TokenStream` or strings and may be broken into two tokens (`-` and positive literal).

### Panics

This function requires that the specified float is finite, for
example if it is infinity or NaN this function will panic.

## `f32_suffixed`

```rust
pub fn f32_suffixed(n: f32) -> Literal
```

`impl Literal`. Stable since 1.29.0.

Creates a new suffixed floating-point literal.

This constructor will create a literal like `1.0f32` where the value
specified is the preceding part of the token and `f32` is the suffix of
the token. This token will always be inferred to be an `f32` in the
compiler.
Literals created from negative numbers might not survive roundtrips through
`TokenStream` or strings and may be broken into two tokens (`-` and positive literal).

### Panics

This function requires that the specified float is finite, for
example if it is infinity or NaN this function will panic.

## `f64_unsuffixed`

```rust
pub fn f64_unsuffixed(n: f64) -> Literal
```

`impl Literal`. Stable since 1.29.0.

Creates a new unsuffixed floating-point literal.

This constructor is similar to those like `Literal::i8_unsuffixed` where
the float's value is emitted directly into the token but no suffix is
used, so it may be inferred to be a `f64` later in the compiler.
Literals created from negative numbers might not survive roundtrips through
`TokenStream` or strings and may be broken into two tokens (`-` and positive literal).

### Panics

This function requires that the specified float is finite, for
example if it is infinity or NaN this function will panic.

## `f64_suffixed`

```rust
pub fn f64_suffixed(n: f64) -> Literal
```

`impl Literal`. Stable since 1.29.0.

Creates a new suffixed floating-point literal.

This constructor will create a literal like `1.0f64` where the value
specified is the preceding part of the token and `f64` is the suffix of
the token. This token will always be inferred to be an `f64` in the
compiler.
Literals created from negative numbers might not survive roundtrips through
`TokenStream` or strings and may be broken into two tokens (`-` and positive literal).

### Panics

This function requires that the specified float is finite, for
example if it is infinity or NaN this function will panic.

Source: [`proc_macro`](https://github.com/rust-lang/rust/blob/1.100.1/library/proc_macro/src/lib.rs#L1424).
