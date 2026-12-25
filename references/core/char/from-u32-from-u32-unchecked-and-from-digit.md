# `std::char`: deprecated functions `from_u32`, `from_u32_unchecked` and `from_digit`

## `from_u32`

```rust
#[must_use]
pub const fn from_u32(i: u32) -> Option<char>
```

`std::char::from_u32`, also `core::char::from_u32`. Stable since 1.0.0; const since 1.67.0. Deprecated since TBD: replaced by the `from_u32` method on `char`.

Converts a `u32` to a `char`. Use [`char::from_u32`](../primitive-types/char-type/integers-and-digits/from-u32-and-from-u32-unchecked.md#from_u32) instead.

## `from_u32_unchecked`

```rust
#[must_use]
pub const unsafe fn from_u32_unchecked(i: u32) -> char
```

`std::char::from_u32_unchecked`, also `core::char::from_u32_unchecked`. Stable since 1.5.0; const since 1.81.0. Deprecated since TBD: replaced by the `from_u32_unchecked` method on `char`.

Converts a `u32` to a `char`, ignoring validity. Use [`char::from_u32_unchecked`](../primitive-types/char-type/integers-and-digits/from-u32-and-from-u32-unchecked.md#from_u32_unchecked)
instead.

## `from_digit`

```rust
#[must_use]
pub const fn from_digit(num: u32, radix: u32) -> Option<char>
```

`std::char::from_digit`, also `core::char::from_digit`. Stable since 1.0.0; const since 1.67.0. Deprecated since TBD: replaced by the `from_digit` method on `char`.

Converts a digit in the given radix to a `char`. Use [`char::from_digit`](../primitive-types/char-type/integers-and-digits/from-digit.md) instead.

Source: [`char`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/char/mod.rs#L132).
