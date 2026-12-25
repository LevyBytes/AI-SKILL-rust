# `[u8]`: `utf8_chunks`

```rust
pub fn utf8_chunks(&self) -> Utf8Chunks<'_>
```

`impl [u8]`. Stable since 1.79.0.

Creates an iterator over the contiguous valid UTF-8 ranges of this
slice, and the non-UTF-8 fragments in between.

See the [`Utf8Chunk`](../../../str/utf8-chunk-struct.md) type for documentation of the items yielded by this iterator.

## Examples

This function formats arbitrary but mostly-UTF-8 bytes into Rust source
code in the form of a C-string literal (`c"..."`).

```rust
use std::fmt::Write as _;

pub fn cstr_literal(bytes: &[u8]) -> String {
    let mut repr = String::new();
    repr.push_str("c\"");
    for chunk in bytes.utf8_chunks() {
        for ch in chunk.valid().chars() {
            // Escapes \0, \t, \r, \n, \\, \', \", and uses \u{...} for non-printable characters.
            write!(repr, "{}", ch.escape_debug()).unwrap();
        }
        for byte in chunk.invalid() {
            write!(repr, "\\x{:02X}", byte).unwrap();
        }
    }
    repr.push('"');
    repr
}

fn main() {
    let lit = cstr_literal(b"\xferris the \xf0\x9f\xa6\x80\x07");
    let expected = stringify!(c"\xFErris the 🦀\u{7}");
    assert_eq!(lit, expected);
}
```

Source: [`lossy.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/lossy.rs#L45).
