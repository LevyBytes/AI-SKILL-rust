# `std::os::windows::ffi::OsStrExt`: `encode_wide` and the `EncodeWide` iterator

## `OsStrExt` trait

```rust
pub trait OsStrExt
```

`std::os::windows::ffi::OsStrExt`. Stable since 1.0.0.

Windows-specific extensions to [`OsStr`](../../../ffi/os-str/os-str-struct/os-str-struct.md).

### `encode_wide`

```rust
fn encode_wide(&self) -> EncodeWide<'_>
```

Required. Stable since 1.0.0.

Re-encodes an `OsStr` as a wide character sequence, i.e., potentially
ill-formed UTF-16.

This is lossless: calling [`OsStringExt::from_wide`](os-string-ext-trait.md#from_wide) and then
`encode_wide` on the result will yield the original code units.
Note that the encoding does not add a final null terminator.

#### Examples

```rust,no_run
use std::ffi::OsString;
use std::os::windows::prelude::*;

// UTF-16 encoding for "Unicode".
let source = [0x0055, 0x006E, 0x0069, 0x0063, 0x006F, 0x0064, 0x0065];

let string = OsString::from_wide(&source[..]);

let result: Vec<u16> = string.encode_wide().collect();
assert_eq!(&source[..], &result[..]);
```

## `EncodeWide` struct

```rust
pub struct EncodeWide<'a> { /* private fields */ }
```

`std::os::windows::ffi::EncodeWide`. Stable since 1.0.0.

Iterator returned by [`OsStrExt::encode_wide`](#encode_wide).

### Trait implementations

```rust
impl<'a> Clone for EncodeWide<'a>
impl Debug for EncodeWide<'_>
impl Iterator for EncodeWide<'_>
impl FusedIterator for EncodeWide<'_>
```

Source: [`ffi.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/windows/ffi.rs#L98).
