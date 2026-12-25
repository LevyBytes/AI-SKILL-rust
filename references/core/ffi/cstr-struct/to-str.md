# `CStr`: `to_str`

```rust
pub const fn to_str(&self) -> Result<&str, Utf8Error>
```

`impl CStr`. Stable since 1.4.0; const since 1.72.0.

Yields a [`&str`](../../primitive-types/str-type/str-type.md) slice if the `CStr` contains valid UTF-8.

If the contents of the `CStr` are valid UTF-8 data, this
function will return the corresponding [`&str`](../../primitive-types/str-type/str-type.md) slice. Otherwise,
it will return an error with details of where UTF-8 validation failed.

## Examples

```rust
assert_eq!(c"foo".to_str(), Ok("foo"));
```

Source: [`c_str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ffi/c_str.rs#L634).
