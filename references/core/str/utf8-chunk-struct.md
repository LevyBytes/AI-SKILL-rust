# `std::str::Utf8Chunk` struct

```rust
pub struct Utf8Chunk<'a> { /* private fields */ }
```

`std::str::Utf8Chunk`, also `core::str::Utf8Chunk`. Stable since 1.79.0.

An item returned by the [`Utf8Chunks`](utf8-chunks-struct.md) iterator.

A `Utf8Chunk` stores a sequence of [`u8`](../primitive-types/integer-types/unsigned-types.md) up to the first broken character
when decoding a UTF-8 string.

## Examples

```rust
// An invalid UTF-8 string
let bytes = b"foo\xF1\x80bar";

// Decode the first `Utf8Chunk`
let chunk = bytes.utf8_chunks().next().unwrap();

// The first three characters are valid UTF-8
assert_eq!("foo", chunk.valid());

// The fourth character is broken
assert_eq!(b"\xF1\x80", chunk.invalid());
```

## `valid`

```rust
#[must_use]
pub fn valid(&self) -> &'a str
```

`impl<'a> Utf8Chunk<'a>`. Stable since 1.79.0.

Returns the next validated UTF-8 substring.

This substring can be empty at the start of the string or between
broken UTF-8 characters.

## `invalid`

```rust
#[must_use]
pub fn invalid(&self) -> &'a [u8]
```

`impl<'a> Utf8Chunk<'a>`. Stable since 1.79.0.

Returns the invalid sequence that caused a failure.

The returned slice will have a maximum length of 3 and starts after the
substring given by [`valid`](#valid). Decoding will resume after this sequence.

If empty, this is the last chunk in the string. If non-empty, an
unexpected byte was encountered or the end of the input was reached
unexpectedly.

Lossy decoding would replace this sequence with [`U+FFFD REPLACEMENT CHARACTER`](../primitive-types/char-type/utf8-and-utf16/replacement-character.md).

## Trait implementations

```rust
impl<'a> Clone for Utf8Chunk<'a>
impl<'a> Debug for Utf8Chunk<'a>
impl<'a> StructuralPartialEq for Utf8Chunk<'a>
impl<'a> PartialEq for Utf8Chunk<'a>
impl<'a> Eq for Utf8Chunk<'a>
```

Source: [`lossy.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/lossy.rs#L72).
