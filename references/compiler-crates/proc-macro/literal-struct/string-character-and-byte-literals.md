# `Literal`: `string`, `character`, `byte_character`, `byte_string` and `c_string`

## `string`

```rust
pub fn string(string: &str) -> Literal
```

`impl Literal`. Stable since 1.29.0.

String literal.

## `character`

```rust
pub fn character(ch: char) -> Literal
```

`impl Literal`. Stable since 1.29.0.

Character literal.

## `byte_character`

```rust
pub fn byte_character(byte: u8) -> Literal
```

`impl Literal`. Stable since 1.79.0.

Byte character literal.

## `byte_string`

```rust
pub fn byte_string(bytes: &[u8]) -> Literal
```

`impl Literal`. Stable since 1.29.0.

Byte string literal.

## `c_string`

```rust
pub fn c_string(string: &CStr) -> Literal
```

`impl Literal`. Stable since 1.79.0.

C string literal.

Source: [`proc_macro`](https://github.com/rust-lang/rust/blob/1.100.1/library/proc_macro/src/lib.rs#L1503).
