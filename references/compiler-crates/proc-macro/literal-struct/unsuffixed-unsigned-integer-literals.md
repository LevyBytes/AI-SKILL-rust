# `Literal`: `u8_unsuffixed`, `u16_unsuffixed`, `u32_unsuffixed` and `u64_unsuffixed`

## `u8_unsuffixed`

```rust
pub fn u8_unsuffixed(n: u8) -> Literal
```

`impl Literal`. Stable since 1.29.0.

Creates a new unsuffixed integer literal with the specified value.

[The value without a suffix in the token, and negative numbers in a `TokenStream`](unsuffixed-signed-integer-literals.md#i8_unsuffixed).

Literals created through this method have the `Span::call_site()`
span by default, which can be configured with the `set_span` method
below.

## `u16_unsuffixed`

```rust
pub fn u16_unsuffixed(n: u16) -> Literal
```

`impl Literal`. Stable since 1.29.0.

Creates a new unsuffixed integer literal with the specified value.

[The value without a suffix in the token, and negative numbers in a `TokenStream`](unsuffixed-signed-integer-literals.md#i8_unsuffixed).

Literals created through this method have the `Span::call_site()`
span by default, which can be configured with the `set_span` method
below.

## `u32_unsuffixed`

```rust
pub fn u32_unsuffixed(n: u32) -> Literal
```

`impl Literal`. Stable since 1.29.0.

Creates a new unsuffixed integer literal with the specified value.

[The value without a suffix in the token, and negative numbers in a `TokenStream`](unsuffixed-signed-integer-literals.md#i8_unsuffixed).

Literals created through this method have the `Span::call_site()`
span by default, which can be configured with the `set_span` method
below.

## `u64_unsuffixed`

```rust
pub fn u64_unsuffixed(n: u64) -> Literal
```

`impl Literal`. Stable since 1.29.0.

Creates a new unsuffixed integer literal with the specified value.

[The value without a suffix in the token, and negative numbers in a `TokenStream`](unsuffixed-signed-integer-literals.md#i8_unsuffixed).

Literals created through this method have the `Span::call_site()`
span by default, which can be configured with the `set_span` method
below.

Source: [`proc_macro`](https://github.com/rust-lang/rust/blob/1.100.1/library/proc_macro/src/lib.rs#L1396).
