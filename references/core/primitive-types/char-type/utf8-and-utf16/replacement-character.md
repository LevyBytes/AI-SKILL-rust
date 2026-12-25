# `char`: `REPLACEMENT_CHARACTER`

```rust
pub const REPLACEMENT_CHARACTER: char = '\u{FFFD}'
```

`impl char`. Stable since 1.52.0.

`U+FFFD REPLACEMENT CHARACTER` (�) is used in Unicode to represent a
decoding error.

It can occur, for example, when giving ill-formed UTF-8 bytes to
[`String::from_utf8_lossy`](../../../../alloc/string/string-struct/construction/from-utf8-lossy-and-from-utf8-lossy-owned.md#from_utf8_lossy).

Source: [`methods.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/char/methods.rs#L92).
