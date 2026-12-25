# `std::os::unix::ffi::OsStrExt`: `from_bytes` and `as_bytes`

```rust
pub trait OsStrExt
```

`std::os::unix::ffi::OsStrExt`. Stable since 1.0.0.

Platform-specific extensions to [`OsStr`](../../../ffi/os-str/os-str-struct/os-str-struct.md).

## `from_bytes`

```rust
fn from_bytes(slice: &[u8]) -> &Self
```

Required. Stable since 1.0.0.

Creates an [`OsStr`](../../../ffi/os-str/os-str-struct/os-str-struct.md) from a byte slice.

See the module documentation for an example.

## `as_bytes`

```rust
fn as_bytes(&self) -> &[u8]
```

Required. Stable since 1.0.0.

Gets the underlying byte view of the [`OsStr`](../../../ffi/os-str/os-str-struct/os-str-struct.md) slice.

See the module documentation for an example.

Source: [`os_str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/ffi/os_str.rs#L39).
