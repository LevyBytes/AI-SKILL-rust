# `Literal`: `u128_suffixed` and `i128_suffixed`

## `u128_suffixed`

```rust
pub fn u128_suffixed(n: u128) -> Literal
```

`impl Literal`. Stable since 1.29.0.

Creates a new suffixed integer literal with the specified value.

[The value and its suffix in the token, and negative numbers in a `TokenStream`](suffixed-signed-integer-literals.md#i8_suffixed).

Literals created through this method have the `Span::call_site()`
span by default, which can be configured with the `set_span` method
below.

## `i128_suffixed`

```rust
pub fn i128_suffixed(n: i128) -> Literal
```

`impl Literal`. Stable since 1.29.0.

Creates a new suffixed integer literal with the specified value.

[The value and its suffix in the token, and negative numbers in a `TokenStream`](suffixed-signed-integer-literals.md#i8_suffixed).

Literals created through this method have the `Span::call_site()`
span by default, which can be configured with the `set_span` method
below.

Source: [`proc_macro`](https://github.com/rust-lang/rust/blob/1.100.1/library/proc_macro/src/lib.rs#L1381).
