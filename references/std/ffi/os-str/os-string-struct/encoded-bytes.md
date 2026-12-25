# `OsString`: `into_encoded_bytes` and `from_encoded_bytes_unchecked`

## `from_encoded_bytes_unchecked`

```rust
pub unsafe fn from_encoded_bytes_unchecked(bytes: Vec<u8>) -> Self
```

`impl OsString`. Stable since 1.74.0.

Converts bytes to an `OsString` without checking that the bytes contains
valid [`OsStr`](../os-str-struct/os-str-struct.md)-encoded data.

The byte encoding is an unspecified, platform-specific, self-synchronizing superset of UTF-8.
By being a self-synchronizing superset of UTF-8, this encoding is also a superset of 7-bit
ASCII.

See the [module's toplevel documentation about conversions](../../converting-os-strings-by-platform.md#conversions) for safe,
cross-platform [conversions](../../converting-os-strings-by-platform.md#conversions) from/to native representations.

### Safety

As the encoding is unspecified, callers must pass in bytes that originated as a mixture of
validated UTF-8 and bytes from [`OsStr::as_encoded_bytes`](../os-str-struct/encoded-bytes.md#as_encoded_bytes) from within the same Rust version
built for the same target platform.  For example, reconstructing an `OsString` from bytes sent
over the network or stored in a file will likely violate these safety rules.

Due to the encoding being self-synchronizing, the bytes from [`OsStr::as_encoded_bytes`](../os-str-struct/encoded-bytes.md#as_encoded_bytes) can be
split either immediately before or immediately after any valid non-empty UTF-8 substring.

### Example

```rust
use std::ffi::OsStr;

let os_str = OsStr::new("Mary had a little lamb");
let bytes = os_str.as_encoded_bytes();
let words = bytes.split(|b| *b == b' ');
let words: Vec<&OsStr> = words.map(|word| {
    // SAFETY:
    // - Each `word` only contains content that originated from `OsStr::as_encoded_bytes`
    // - Only split with ASCII whitespace which is a non-empty UTF-8 substring
    unsafe { OsStr::from_encoded_bytes_unchecked(word) }
}).collect();
```

## `into_encoded_bytes`

```rust
pub fn into_encoded_bytes(self) -> Vec<u8>
```

`impl OsString`. Stable since 1.74.0.

Converts the `OsString` into a byte vector.  To convert the byte vector back into an
`OsString`, use the [`OsString::from_encoded_bytes_unchecked`](#from_encoded_bytes_unchecked) function.

The byte encoding is an unspecified, platform-specific, self-synchronizing superset of UTF-8.
By being a self-synchronizing superset of UTF-8, this encoding is also a superset of 7-bit
ASCII.

Note: As the encoding is unspecified, any sub-slice of bytes that is not valid UTF-8 should
be treated as opaque and only comparable within the same Rust version built for the same
target platform.  For example, sending the bytes over the network or storing it in a file
will likely result in incompatible data.  See [`OsString`](os-string-struct.md) for more encoding details
and [`std::ffi`](../../c-strings-compared-with-rust-strings.md) for platform-specific, specified conversions.

Source: [`os_str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/ffi/os_str.rs#L177).
