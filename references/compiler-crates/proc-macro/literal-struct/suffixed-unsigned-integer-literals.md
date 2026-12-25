# `Literal`: `u8_suffixed`, `u16_suffixed`, `u32_suffixed` and `u64_suffixed`

## `u8_suffixed`

```rust
pub fn u8_suffixed(n: u8) -> Literal
```

`impl Literal`. Stable since 1.29.0.

Creates a new suffixed integer literal with the specified value.

[The value and its suffix in the token, and negative numbers in a `TokenStream`](suffixed-signed-integer-literals.md#i8_suffixed).

Literals created through this method have the `Span::call_site()`
span by default, which can be configured with the `set_span` method
below.

## `u16_suffixed`

```rust
pub fn u16_suffixed(n: u16) -> Literal
```

`impl Literal`. Stable since 1.29.0.

Creates a new suffixed integer literal with the specified value.

[The value and its suffix in the token, and negative numbers in a `TokenStream`](suffixed-signed-integer-literals.md#i8_suffixed).

Literals created through this method have the `Span::call_site()`
span by default, which can be configured with the `set_span` method
below.

## `u32_suffixed`

```rust
pub fn u32_suffixed(n: u32) -> Literal
```

`impl Literal`. Stable since 1.29.0.

Creates a new suffixed integer literal with the specified value.

[The value and its suffix in the token, and negative numbers in a `TokenStream`](suffixed-signed-integer-literals.md#i8_suffixed).

Literals created through this method have the `Span::call_site()`
span by default, which can be configured with the `set_span` method
below.

## `u64_suffixed`

```rust
pub fn u64_suffixed(n: u64) -> Literal
```

`impl Literal`. Stable since 1.29.0.

Creates a new suffixed integer literal with the specified value.

[The value and its suffix in the token, and negative numbers in a `TokenStream`](suffixed-signed-integer-literals.md#i8_suffixed).

Literals created through this method have the `Span::call_site()`
span by default, which can be configured with the `set_span` method
below.

Source: [`proc_macro`](https://github.com/rust-lang/rust/blob/1.100.1/library/proc_macro/src/lib.rs#L1381).
