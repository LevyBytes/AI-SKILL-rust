# `OsStr`: `len` and `is_empty`

## `is_empty`

```rust
#[must_use]
pub fn is_empty(&self) -> bool
```

`impl OsStr`. Stable since 1.9.0.

Checks whether the `OsStr` is empty.

### Examples

```rust
use std::ffi::OsStr;

let os_str = OsStr::new("");
assert!(os_str.is_empty());

let os_str = OsStr::new("foo");
assert!(!os_str.is_empty());
```

## `len`

```rust
#[must_use]
pub fn len(&self) -> usize
```

`impl OsStr`. Stable since 1.9.0.

Returns the length of this `OsStr`.

Note that this does **not** return the number of bytes in the string in
OS string form.

The length returned is that of the underlying storage used by `OsStr`.
As discussed in the [`OsString`](../os-string-struct/os-string-struct.md) introduction, [`OsString`](../os-string-struct/os-string-struct.md) and `OsStr`
store strings in a form best suited for cheap inter-conversion between
native-platform and Rust string forms, which may differ significantly
from both of them, including in storage size and encoding.

This number is simply useful for passing to other methods, like
[`OsString::with_capacity`](../os-string-struct/new-with-capacity-and-default.md#with_capacity) to avoid reallocations.

See the main `OsString` documentation information about encoding and capacity units.

### Examples

```rust
use std::ffi::OsStr;

let os_str = OsStr::new("");
assert_eq!(os_str.len(), 0);

let os_str = OsStr::new("foo");
assert_eq!(os_str.len(), 3);
```

Source: [`os_str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/ffi/os_str.rs#L1005).
