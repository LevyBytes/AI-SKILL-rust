# `CStr`: `to_bytes` and `to_bytes_with_nul`

## `to_bytes`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn to_bytes(&self) -> &[u8]
```

`impl CStr`. Stable since 1.0.0; const since 1.72.0.

Converts this C string to a byte slice.

The returned slice will **not** contain the trailing nul terminator that this C
string has.

> **Note**: This method is currently implemented as a constant-time
> cast, but it is planned to alter its definition in the future to
> perform the length calculation whenever this method is called.

### Examples

```rust
assert_eq!(c"foo".to_bytes(), b"foo");
```

## `to_bytes_with_nul`

```rust
#[must_use = "this returns the result of the operation, without modifying the original"]
pub const fn to_bytes_with_nul(&self) -> &[u8]
```

`impl CStr`. Stable since 1.0.0; const since 1.72.0.

Converts this C string to a byte slice containing the trailing 0 byte.

This function is the equivalent of [`CStr::to_bytes`](#to_bytes) except that it
will retain the trailing nul terminator instead of chopping it off.

> **Note**: This method is currently implemented as a 0-cost cast, but
> it is planned to alter its definition in the future to perform the
> length calculation whenever this method is called.

### Examples

```rust
assert_eq!(c"foo".to_bytes_with_nul(), b"foo\0");
```

Source: [`c_str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ffi/c_str.rs#L564).
