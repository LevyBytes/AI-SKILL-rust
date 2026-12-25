# `std::char::decode_utf16` function with `DecodeUtf16` and `DecodeUtf16Error`

## `decode_utf16`

```rust
pub fn decode_utf16<I: IntoIterator<Item = u16>>(iter: I) -> DecodeUtf16<I::IntoIter>
```

`std::char::decode_utf16`, also `core::char::decode_utf16`. Stable since 1.9.0. Deprecated since TBD: replaced by the `decode_utf16` method on `char`.

Creates an iterator over the UTF-16 encoded code points in `iter`, returning
unpaired surrogates as `Err`s. Use [`char::decode_utf16`](../primitive-types/char-type/utf8-and-utf16/decode-utf16.md) instead.

## `DecodeUtf16` struct

```rust
pub struct DecodeUtf16<I>
where
    I: Iterator<Item = u16>,
{ /* private fields */ }
```

`std::char::DecodeUtf16`, also `core::char::DecodeUtf16`. Stable since 1.9.0.

An iterator that decodes UTF-16 encoded code points from an iterator of `u16`s.

This `struct` is created by the [`decode_utf16`](../primitive-types/char-type/utf8-and-utf16/decode-utf16.md) method on [`char`](../primitive-types/char-type/char-type.md). See its
documentation for more.

### Trait implementations

```rust
impl<I> Clone for DecodeUtf16<I> where I: Iterator<Item = u16> + Clone
impl<I> Debug for DecodeUtf16<I> where I: Iterator<Item = u16> + Debug
impl<I: Iterator<Item = u16>> Iterator for DecodeUtf16<I>
impl<I: Iterator<Item = u16> + FusedIterator> FusedIterator for DecodeUtf16<I>
```

## `DecodeUtf16Error` struct

```rust
pub struct DecodeUtf16Error { /* private fields */ }
```

`std::char::DecodeUtf16Error`, also `core::char::DecodeUtf16Error`. Stable since 1.9.0.

An error that can be returned when decoding UTF-16 code points.

This `struct` is created when using the `DecodeUtf16` type.

### `unpaired_surrogate`

```rust
#[must_use]
pub fn unpaired_surrogate(&self) -> u16
```

`impl DecodeUtf16Error`. Stable since 1.9.0.

Returns the unpaired surrogate which caused this error.

### Trait implementations

```rust
impl Debug for DecodeUtf16Error
impl Clone for DecodeUtf16Error
impl Eq for DecodeUtf16Error
impl StructuralPartialEq for DecodeUtf16Error
impl PartialEq for DecodeUtf16Error
impl Display for DecodeUtf16Error
impl Error for DecodeUtf16Error
```

Source: [`char`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/char/mod.rs#L122), [`decode.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/char/decode.rs).
