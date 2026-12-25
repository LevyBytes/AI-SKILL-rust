# `core::str::next_code_point` and `utf8_char_width`: internal UTF-8 decoding helpers

## `next_code_point`

```rust
pub unsafe fn next_code_point<'a, I: Iterator<Item = &'a u8>>(
    bytes: &mut I,
) -> Option<u32>
```

`core::str::next_code_point`. Nightly-only: `str_internals`.

Reads the next code point out of a byte iterator (assuming a
UTF-8-like encoding).

### Safety

`bytes` must produce a valid UTF-8-like (UTF-8 or WTF-8) string

## `utf8_char_width`

```rust
#[must_use]
pub const fn utf8_char_width(b: u8) -> usize
```

`core::str::utf8_char_width`. Nightly-only: `str_internals`.

Given a first byte, determines how many bytes are in this UTF-8 character.

Source: [`validations.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/validations.rs#L35).
