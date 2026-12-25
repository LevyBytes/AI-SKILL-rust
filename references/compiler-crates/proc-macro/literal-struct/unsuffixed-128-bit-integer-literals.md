# `Literal`: `u128_unsuffixed` and `i128_unsuffixed`

## `u128_unsuffixed`

```rust
pub fn u128_unsuffixed(n: u128) -> Literal
```

`impl Literal`. Stable since 1.29.0.

Creates a new unsuffixed integer literal with the specified value.

[The value without a suffix in the token, and negative numbers in a `TokenStream`](unsuffixed-signed-integer-literals.md#i8_unsuffixed).

Literals created through this method have the `Span::call_site()`
span by default, which can be configured with the `set_span` method
below.

## `i128_unsuffixed`

```rust
pub fn i128_unsuffixed(n: i128) -> Literal
```

`impl Literal`. Stable since 1.29.0.

Creates a new unsuffixed integer literal with the specified value.

[The value without a suffix in the token, and negative numbers in a `TokenStream`](unsuffixed-signed-integer-literals.md#i8_unsuffixed).

Literals created through this method have the `Span::call_site()`
span by default, which can be configured with the `set_span` method
below.

Source: [`proc_macro`](https://github.com/rust-lang/rust/blob/1.100.1/library/proc_macro/src/lib.rs#L1396).
