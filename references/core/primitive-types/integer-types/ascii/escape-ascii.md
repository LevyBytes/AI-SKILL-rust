# `u8`: escaped output with `escape_ascii`

```rust
#[must_use = "this returns the escaped byte as an iterator, without modifying the original"]
pub fn escape_ascii(self) -> EscapeDefault
```

`impl u8`. Stable since 1.60.0.

Returns an iterator that produces an escaped version of a `u8`,
treating it as an ASCII character.

The behavior is identical to [`ascii::escape_default`](../../../ascii-module.md#escape_default).

## Examples

```rust
assert_eq!("0", b'0'.escape_ascii().to_string());
assert_eq!("\\t", b'\t'.escape_ascii().to_string());
assert_eq!("\\r", b'\r'.escape_ascii().to_string());
assert_eq!("\\n", b'\n'.escape_ascii().to_string());
assert_eq!("\\'", b'\''.escape_ascii().to_string());
assert_eq!("\\\"", b'"'.escape_ascii().to_string());
assert_eq!("\\\\", b'\\'.escape_ascii().to_string());
assert_eq!("\\x9d", b'\x9d'.escape_ascii().to_string());
```

Source: [`num`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/num/mod.rs#L1227).
