# `str`: `encode_utf16`

```rust
#[must_use = "this returns the encoded string as an iterator, without modifying the original"]
pub fn encode_utf16(&self) -> EncodeUtf16<'_>
```

`impl str`. Stable since 1.8.0.

Returns an iterator of `u16` over the string encoded
as native endian UTF-16 (without byte-order mark).

## Examples

```rust
let text = "Zażółć gęślą jaźń";

let utf8_len = text.len();
let utf16_len = text.encode_utf16().count();

assert!(utf16_len <= utf8_len);
```

Source: [`str`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/str/mod.rs#L1356).
