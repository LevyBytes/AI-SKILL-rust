# `std::ffi` module: converting OS strings on Unix, Windows and other platforms

## Conversions

### On Unix

On Unix, [`OsStr`](os-str/os-str-struct/os-str-struct.md) implements the
[`std::os::unix::ffi::OsStrExt`](../os/unix/ffi/os-str-ext-trait.md) trait, which
augments it with two methods, [`from_bytes`](../os/unix/ffi/os-str-ext-trait.md#from_bytes) and [`as_bytes`](../os/unix/ffi/os-str-ext-trait.md#as_bytes).
These do inexpensive conversions from and to byte slices.

Additionally, on Unix [`OsString`](os-str/os-string-struct/os-string-struct.md) implements the
[`std::os::unix::ffi::OsStringExt`](../os/unix/ffi/os-string-ext-trait.md) trait,
which provides [`from_vec`](../os/unix/ffi/os-string-ext-trait.md#from_vec) and [`into_vec`](../os/unix/ffi/os-string-ext-trait.md#into_vec) methods that consume
their arguments, and take or produce vectors of [`u8`](../../core/primitive-types/integer-types/unsigned-types.md).

### On Windows

An [`OsStr`](os-str/os-str-struct/os-str-struct.md) can be losslessly converted to a native Windows string. And
a native Windows string can be losslessly converted to an [`OsString`](os-str/os-string-struct/os-string-struct.md).

On Windows, [`OsStr`](os-str/os-str-struct/os-str-struct.md) implements the
[`std::os::windows::ffi::OsStrExt`](../os/windows/ffi/os-str-ext-trait-and-encode-wide.md) trait,
which provides an [`encode_wide`](../os/windows/ffi/os-str-ext-trait-and-encode-wide.md#encode_wide) method. This provides an
iterator that can be [`collect`](../../core/iter/iterator-trait/collecting/collect.md)ed into a vector of [`u16`](../../core/primitive-types/integer-types/unsigned-types.md). After a nul
characters is appended, this is the same as a native Windows string.

Additionally, on Windows [`OsString`](os-str/os-string-struct/os-string-struct.md) implements the
[`std::os::windows:ffi::OsStringExt`](../os/windows/ffi/os-string-ext-trait.md)
trait, which provides a [`from_wide`](../os/windows/ffi/os-string-ext-trait.md#from_wide) method to convert a native Windows
string (without the terminating nul character) to an [`OsString`](os-str/os-string-struct/os-string-struct.md).

### Other platforms

Many other platforms provide their own extension traits in a
`std::os::*::ffi` module.

### On all platforms

On all platforms, [`OsStr`](os-str/os-str-struct/os-str-struct.md) consists of a sequence of bytes that is encoded as a superset of
UTF-8; see [`OsString`](os-str/os-string-struct/os-string-struct.md) for more details on its encoding on different platforms.

For limited, inexpensive conversions from and to bytes, see [`OsStr::as_encoded_bytes`](os-str/os-str-struct/encoded-bytes.md#as_encoded_bytes) and
[`OsStr::from_encoded_bytes_unchecked`](os-str/os-str-struct/encoded-bytes.md#from_encoded_bytes_unchecked).

For basic string processing, see [`OsStr::slice_encoded_bytes`](os-str/os-str-struct/slice-encoded-bytes.md).

Source: [`ffi`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/ffi/mod.rs).
