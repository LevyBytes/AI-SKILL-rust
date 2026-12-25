# `Utf8Error`: `valid_up_to` and `error_len`

## `valid_up_to`

```rust
#[must_use]
pub const fn valid_up_to(&self) -> usize
```

`impl Utf8Error`. Stable since 1.5.0; const since 1.63.0.

Returns the index in the given string up to which valid UTF-8 was
verified.

It is the maximum index such that `from_utf8(&input[..index])`
would return `Ok(_)`.

### Examples

Basic usage:

```rust
use std::str;

// some invalid bytes, in a vector
let sparkle_heart = vec![0, 159, 146, 150];

// std::str::from_utf8 returns a Utf8Error
let error = str::from_utf8(&sparkle_heart).unwrap_err();

// the second byte is invalid here
assert_eq!(1, error.valid_up_to());
```

## `error_len`

```rust
#[must_use]
pub const fn error_len(&self) -> Option<usize>
```

`impl Utf8Error`. Stable since 1.20.0; const since 1.63.0.

Provides more information about the failure:

* `None`: the end of the input was reached unexpectedly.
  `self.valid_up_to()` is 1 to 3 bytes from the end of the input.
  If a byte stream (such as a file or a network socket) is being decoded incrementally,
  this could be a valid `char` whose UTF-8 byte sequence is spanning multiple chunks.

* `Some(len)`: an unexpected byte was encountered.
  The length provided is that of the invalid byte sequence
  that starts at the index given by `valid_up_to()`.
  Decoding should resume after that sequence
  (after inserting a [`U+FFFD REPLACEMENT CHARACTER`](../char/max-replacement-character-and-unicode-version.md)) in case of
  lossy decoding.

Source: [`error.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/error.rs#L79).
