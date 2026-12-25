# `OsString`: `capacity`

```rust
#[must_use]
pub fn capacity(&self) -> usize
```

`impl OsString`. Stable since 1.9.0.

Returns the capacity this `OsString` can hold without reallocating.

See the main `OsString` documentation information about encoding and capacity units.

## Examples

```rust
use std::ffi::OsString;

let os_string = OsString::with_capacity(10);
assert!(os_string.capacity() >= 10);
```

Source: [`os_str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/ffi/os_str.rs#L343).
