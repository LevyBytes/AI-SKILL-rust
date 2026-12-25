# `std::ffi::OsStr` struct

`std::ffi::os_str::OsStr`, also `std::ffi::OsStr`.

```rust
#[repr(transparent)]
pub struct OsStr { /* private fields */ }
```

Stable since 1.0.0.

Borrowed reference to an OS string (see [`OsString`](../os-string-struct/os-string-struct.md)).

This type represents a borrowed reference to a string in the operating system's preferred
representation.

`&OsStr` is to [`OsString`](../os-string-struct/os-string-struct.md) as [`&str`](../../../../core/primitive-types/str-type/str-type.md) is to [`String`](../../../../alloc/string/string-struct/string-struct.md): the
former in each pair are borrowed references; the latter are owned strings.

See the [module's toplevel documentation about conversions](../../converting-os-strings-by-platform.md#conversions) for a discussion on
the traits which `OsStr` implements for [conversions](../../converting-os-strings-by-platform.md#conversions) from/to native representations.

Source: [`os_str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/ffi/os_str.rs#L116).
