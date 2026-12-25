# `Literal`: `i8_suffixed`, `i16_suffixed`, `i32_suffixed` and `i64_suffixed`

## `i8_suffixed`

```rust
pub fn i8_suffixed(n: i8) -> Literal
```

`impl Literal`. Stable since 1.29.0.

Creates a new suffixed integer literal with the specified value.

This function will create an integer like `1u32` where the integer
value specified is the first part of the token and the integral is
also suffixed at the end.
Literals created from negative numbers might not survive round-trips through
`TokenStream` or strings and may be broken into two tokens (`-` and positive literal).

Literals created through this method have the `Span::call_site()`
span by default, which can be configured with the `set_span` method
below.

## `i16_suffixed`

```rust
pub fn i16_suffixed(n: i16) -> Literal
```

`impl Literal`. Stable since 1.29.0.

Creates a new suffixed integer literal with the specified value.

This function will create an integer like `1u32` where the integer
value specified is the first part of the token and the integral is
also suffixed at the end.
Literals created from negative numbers might not survive round-trips through
`TokenStream` or strings and may be broken into two tokens (`-` and positive literal).

Literals created through this method have the `Span::call_site()`
span by default, which can be configured with the `set_span` method
below.

## `i32_suffixed`

```rust
pub fn i32_suffixed(n: i32) -> Literal
```

`impl Literal`. Stable since 1.29.0.

Creates a new suffixed integer literal with the specified value.

This function will create an integer like `1u32` where the integer
value specified is the first part of the token and the integral is
also suffixed at the end.
Literals created from negative numbers might not survive round-trips through
`TokenStream` or strings and may be broken into two tokens (`-` and positive literal).

Literals created through this method have the `Span::call_site()`
span by default, which can be configured with the `set_span` method
below.

## `i64_suffixed`

```rust
pub fn i64_suffixed(n: i64) -> Literal
```

`impl Literal`. Stable since 1.29.0.

Creates a new suffixed integer literal with the specified value.

This function will create an integer like `1u32` where the integer
value specified is the first part of the token and the integral is
also suffixed at the end.
Literals created from negative numbers might not survive round-trips through
`TokenStream` or strings and may be broken into two tokens (`-` and positive literal).

Literals created through this method have the `Span::call_site()`
span by default, which can be configured with the `set_span` method
below.

Source: [`proc_macro`](https://github.com/rust-lang/rust/blob/1.100.1/library/proc_macro/src/lib.rs#L1381).
