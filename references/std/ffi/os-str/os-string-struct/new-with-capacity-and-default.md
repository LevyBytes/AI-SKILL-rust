# `OsString`: `new`, `with_capacity` and the empty default

## `new`

```rust
#[must_use]
pub const fn new() -> OsString
```

`impl OsString`. Stable since 1.0.0; const since 1.91.0.

Constructs a new empty `OsString`.

### Examples

```rust
use std::ffi::OsString;

let os_string = OsString::new();
```

## `with_capacity`

```rust
#[must_use]
pub fn with_capacity(capacity: usize) -> OsString
```

`impl OsString`. Stable since 1.9.0.

Creates a new `OsString` with at least the given capacity.

The string will be able to hold at least `capacity` length units of other
OS strings without reallocating. This method is allowed to allocate for
more units than `capacity`. If `capacity` is 0, the string will not
allocate.

See the main `OsString` documentation information about encoding and capacity units.

### Examples

```rust
use std::ffi::OsString;

let mut os_string = OsString::with_capacity(10);
let capacity = os_string.capacity();

// This push is done without reallocating
os_string.push("foo");

assert_eq!(capacity, os_string.capacity());
```

## `Default` for `OsString`

```rust
impl Default for OsString {
    fn default() -> OsString;
}
```

Stable since 1.9.0.

Constructs an empty `OsString`.

Source: [`os_str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/ffi/os_str.rs#L134).
