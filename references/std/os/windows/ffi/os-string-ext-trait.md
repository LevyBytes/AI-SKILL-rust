# `std::os::windows::ffi::OsStringExt`: `from_wide`

```rust
pub trait OsStringExt
```

`std::os::windows::ffi::OsStringExt`. Stable since 1.0.0.

Windows-specific extensions to [`OsString`](../../../ffi/os-str/os-string-struct/os-string-struct.md).

## `from_wide`

```rust
fn from_wide(wide: &[u16]) -> Self
```

Required. Stable since 1.0.0.

Creates an `OsString` from a potentially ill-formed UTF-16 slice of
16-bit code units.

This is lossless: calling [`OsStrExt::encode_wide`](os-str-ext-trait-and-encode-wide.md#encode_wide) on the resulting string
will always return the original code units.

### Examples

```rust,no_run
use std::ffi::OsString;
use std::os::windows::prelude::*;

// UTF-16 encoding for "Unicode".
let source = [0x0055, 0x006E, 0x0069, 0x0063, 0x006F, 0x0064, 0x0065];

let string = OsString::from_wide(&source[..]);
```

Source: [`ffi.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/windows/ffi.rs#L66).
