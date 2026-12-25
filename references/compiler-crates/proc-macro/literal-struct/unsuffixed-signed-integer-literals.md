# `Literal`: `i8_unsuffixed`, `i16_unsuffixed`, `i32_unsuffixed` and `i64_unsuffixed`

## `i8_unsuffixed`

```rust
pub fn i8_unsuffixed(n: i8) -> Literal
```

`impl Literal`. Stable since 1.29.0.

Creates a new unsuffixed integer literal with the specified value.

This function will create an integer like `1` where the integer
value specified is the first part of the token. No suffix is
specified on this token, meaning that invocations like
`Literal::i8_unsuffixed(1)` are equivalent to
`Literal::u32_unsuffixed(1)`.
Literals created from negative numbers might not survive roundtrips through
`TokenStream` or strings and may be broken into two tokens (`-` and positive literal).

Literals created through this method have the `Span::call_site()`
span by default, which can be configured with the `set_span` method
below.

## `i16_unsuffixed`

```rust
pub fn i16_unsuffixed(n: i16) -> Literal
```

`impl Literal`. Stable since 1.29.0.

Creates a new unsuffixed integer literal with the specified value.

This function will create an integer like `1` where the integer
value specified is the first part of the token. No suffix is
specified on this token, meaning that invocations like
`Literal::i8_unsuffixed(1)` are equivalent to
`Literal::u32_unsuffixed(1)`.
Literals created from negative numbers might not survive roundtrips through
`TokenStream` or strings and may be broken into two tokens (`-` and positive literal).

Literals created through this method have the `Span::call_site()`
span by default, which can be configured with the `set_span` method
below.

## `i32_unsuffixed`

```rust
pub fn i32_unsuffixed(n: i32) -> Literal
```

`impl Literal`. Stable since 1.29.0.

Creates a new unsuffixed integer literal with the specified value.

This function will create an integer like `1` where the integer
value specified is the first part of the token. No suffix is
specified on this token, meaning that invocations like
`Literal::i8_unsuffixed(1)` are equivalent to
`Literal::u32_unsuffixed(1)`.
Literals created from negative numbers might not survive roundtrips through
`TokenStream` or strings and may be broken into two tokens (`-` and positive literal).

Literals created through this method have the `Span::call_site()`
span by default, which can be configured with the `set_span` method
below.

## `i64_unsuffixed`

```rust
pub fn i64_unsuffixed(n: i64) -> Literal
```

`impl Literal`. Stable since 1.29.0.

Creates a new unsuffixed integer literal with the specified value.

This function will create an integer like `1` where the integer
value specified is the first part of the token. No suffix is
specified on this token, meaning that invocations like
`Literal::i8_unsuffixed(1)` are equivalent to
`Literal::u32_unsuffixed(1)`.
Literals created from negative numbers might not survive roundtrips through
`TokenStream` or strings and may be broken into two tokens (`-` and positive literal).

Literals created through this method have the `Span::call_site()`
span by default, which can be configured with the `set_span` method
below.

Source: [`proc_macro`](https://github.com/rust-lang/rust/blob/1.100.1/library/proc_macro/src/lib.rs#L1396).
