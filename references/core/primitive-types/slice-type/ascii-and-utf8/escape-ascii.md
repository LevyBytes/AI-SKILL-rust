# `[u8]`: `escape_ascii`

```rust
#[must_use = "this returns the escaped bytes as an iterator, without modifying the original"]
pub fn escape_ascii(&self) -> EscapeAscii<'_>
```

`impl [u8]`. Stable since 1.60.0.

Returns an iterator that produces an escaped version of this slice,
treating it as an ASCII string.

## Examples

```rust
let s = b"0\t\r\n'\"\\\x9d";
let escaped = s.escape_ascii().to_string();
assert_eq!(escaped, "0\\t\\r\\n\\'\\\"\\\\\\x9d");
```

Source: [`ascii.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/ascii.rs#L230).
