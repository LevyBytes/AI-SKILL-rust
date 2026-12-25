# `std::os::unix::ffi::OsStringExt`: `from_vec` and `into_vec`

```rust
pub trait OsStringExt
```

`std::os::unix::ffi::OsStringExt`. Stable since 1.0.0.

Platform-specific extensions to [`OsString`](../../../ffi/os-str/os-string-struct/os-string-struct.md).

## `from_vec`

```rust
fn from_vec(vec: Vec<u8>) -> Self
```

Required. Stable since 1.0.0.

Creates an [`OsString`](../../../ffi/os-str/os-string-struct/os-string-struct.md) from a byte vector.

See the module documentation for an example.

## `into_vec`

```rust
fn into_vec(self) -> Vec<u8>
```

Required. Stable since 1.0.0.

Yields the underlying byte vector of this [`OsString`](../../../ffi/os-str/os-string-struct/os-string-struct.md).

See the module documentation for an example.

Source: [`os_str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/ffi/os_str.rs#L11).
