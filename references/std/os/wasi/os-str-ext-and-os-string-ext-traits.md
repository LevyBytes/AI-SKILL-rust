# `std::os::wasi::ffi`: `OsStrExt` and `OsStringExt`

## `os::wasi::ffi` module

Module `std::os::wasi::ffi`. Stable since 1.0.0.

WASI-specific extensions to primitives in the [`std::ffi`](../../ffi/c-strings-compared-with-rust-strings.md) module

## `OsStrExt` trait

```rust
pub trait OsStrExt
```

`std::os::wasi::ffi::OsStrExt`. Stable since 1.0.0.

Platform-specific extensions to [`OsStr`](../../ffi/os-str/os-str-struct/os-str-struct.md).

### `from_bytes`

```rust
fn from_bytes(slice: &[u8]) -> &Self
```

Required. Stable since 1.0.0.

Creates an [`OsStr`](../../ffi/os-str/os-str-struct/os-str-struct.md) from a byte slice.

See the module documentation for an example.

### `as_bytes`

```rust
fn as_bytes(&self) -> &[u8]
```

Required. Stable since 1.0.0.

Gets the underlying byte view of the [`OsStr`](../../ffi/os-str/os-str-struct/os-str-struct.md) slice.

See the module documentation for an example.

## `OsStringExt` trait

```rust
pub trait OsStringExt
```

`std::os::wasi::ffi::OsStringExt`. Stable since 1.0.0.

Platform-specific extensions to [`OsString`](../../ffi/os-str/os-string-struct/os-string-struct.md).

### `from_vec`

```rust
fn from_vec(vec: Vec<u8>) -> Self
```

Required. Stable since 1.0.0.

Creates an [`OsString`](../../ffi/os-str/os-string-struct/os-string-struct.md) from a byte vector.

See the module documentation for an example.

### `into_vec`

```rust
fn into_vec(self) -> Vec<u8>
```

Required. Stable since 1.0.0.

Yields the underlying byte vector of this [`OsString`](../../ffi/os-str/os-string-struct/os-string-struct.md).

See the module documentation for an example.

Source: [`ffi.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/wasi/ffi.rs), [`os_str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/ffi/os_str.rs).
