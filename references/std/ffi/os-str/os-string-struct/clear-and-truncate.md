# `OsString`: `clear` and `truncate`

## `clear`

```rust
pub fn clear(&mut self)
```

`impl OsString`. Stable since 1.9.0.

Truncates the `OsString` to zero length.

### Examples

```rust
use std::ffi::OsString;

let mut os_string = OsString::from("foo");
assert_eq!(&os_string, "foo");

os_string.clear();
assert_eq!(&os_string, "");
```

## `truncate`

```rust
pub fn truncate(&mut self, len: usize)
```

`impl OsString`. Nightly-only: `os_string_truncate`.

Truncate the `OsString` to the specified length.

If `new_len` is greater than the string's current length, this has no
effect.

### Panics

Panics if `len` does not lie on a valid `OsStr` boundary
(as described in [`OsStr::slice_encoded_bytes`](../os-str-struct/slice-encoded-bytes.md)).

Source: [`os_str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/ffi/os_str.rs#L324).
