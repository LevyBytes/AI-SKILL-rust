# `Char`: `to_u8`, `to_char` and `as_str`

## `to_u8`

```rust
pub const fn to_u8(self) -> u8
```

`impl AsciiChar`. Nightly-only: `ascii_char`.

Gets this ASCII character as a byte.

## `to_char`

```rust
pub const fn to_char(self) -> char
```

`impl AsciiChar`. Nightly-only: `ascii_char`.

Gets this ASCII character as a `char` Unicode Scalar Value.

## `as_str`

```rust
pub const fn as_str(&self) -> &str
```

`impl AsciiChar`. Nightly-only: `ascii_char`.

Views this ASCII character as a one-code-unit UTF-8 `str`.

Source: [`ascii_char.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ascii/ascii_char.rs#L540).
