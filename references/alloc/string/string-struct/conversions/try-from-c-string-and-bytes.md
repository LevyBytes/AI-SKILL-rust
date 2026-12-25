# `String`: `TryFrom<CString>` and `TryFrom<Vec<u8>>`

## `TryFrom<CString>` for `String`

```rust
impl TryFrom<CString> for String {
    fn try_from(value: CString) -> Result<Self, Self::Error>;
}
```

Stable since 1.85.0.

Converts a [`CString`](../../../ffi-c-str/cstring-struct/cstring-struct.md) into a [`String`](../string-struct.md) if it contains valid UTF-8 data.

This method is equivalent to [`CString::into_string`](../../../ffi-c-str/cstring-struct/into-string-and-try-from.md#into_string).

## `TryFrom<Vec<u8>>` for `String`

```rust
impl TryFrom<Vec<u8>> for String {
    fn try_from(bytes: Vec<u8>) -> Result<Self, Self::Error>;
}
```

Stable since 1.87.0.

Converts the given [`Vec<u8>`](../../../vec/vec-struct/vec-struct.md) into a  [`String`](../string-struct.md) if it contains valid UTF-8 data.

### Examples

```rust
let s1 = b"hello world".to_vec();
let v1 = String::try_from(s1).unwrap();
assert_eq!(v1, "hello world");

```

Source: [`c_str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/ffi/c_str.rs#L854), [`string.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/string.rs).
