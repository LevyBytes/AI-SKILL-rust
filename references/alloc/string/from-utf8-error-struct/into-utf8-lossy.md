# `FromUtf8Error`: `into_utf8_lossy`

```rust
#[must_use]
pub fn into_utf8_lossy(self) -> String
```

`impl FromUtf8Error`. Stable since 1.99.0.

Converts the bytes into a `String` lossily, substituting invalid UTF-8
sequences with replacement characters.

See [`String::from_utf8_lossy`](../string-struct/construction/from-utf8-lossy-and-from-utf8-lossy-owned.md#from_utf8_lossy) for more details on replacement of
invalid sequences, and [`String::from_utf8_lossy_owned`](../string-struct/construction/from-utf8-lossy-and-from-utf8-lossy-owned.md#from_utf8_lossy_owned) for the
`String` function which corresponds to this function.

This is useful in conjunction with [`String::from_utf8`](../string-struct/construction/from-utf8-and-from-utf8-unchecked.md#from_utf8) when you need
to branch on whether the bytes are valid UTF-8, but still want to
recover a lossily converted `String` in the error case. Use
[`String::from_utf8_lossy_owned`](../string-struct/construction/from-utf8-lossy-and-from-utf8-lossy-owned.md#from_utf8_lossy_owned) if you always need a lossily converted
`String`.

Since the original [`String::from_utf8`](../string-struct/construction/from-utf8-and-from-utf8-unchecked.md#from_utf8) error records where validation
stopped, this method does not need to re-check the already valid prefix
of the byte sequence.

## Examples

```rust
// some invalid bytes
let input: Vec<u8> = b"Hello \xF0\x90\x80World".into();

let (output, had_invalid_utf8) = match String::from_utf8(input) {
    Ok(output) => (output, false),
    Err(error) => {
        // The bytes were not valid UTF-8, but we can still recover a string.
        (error.into_utf8_lossy(), true)
    }
};

assert_eq!(String::from("Hello �World"), output);
assert!(had_invalid_utf8);
```

Source: [`string.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/string.rs#L2324).
