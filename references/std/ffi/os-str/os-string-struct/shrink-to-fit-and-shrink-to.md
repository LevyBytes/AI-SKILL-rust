# `OsString`: `shrink_to_fit` and `shrink_to`

## `shrink_to_fit`

```rust
pub fn shrink_to_fit(&mut self)
```

`impl OsString`. Stable since 1.19.0.

Shrinks the capacity of the `OsString` to match its length.

See the main `OsString` documentation information about encoding and capacity units.

### Examples

```rust
use std::ffi::OsString;

let mut s = OsString::from("foo");

s.reserve(100);
assert!(s.capacity() >= 100);

s.shrink_to_fit();
assert_eq!(3, s.capacity());
```

## `shrink_to`

```rust
pub fn shrink_to(&mut self, min_capacity: usize)
```

`impl OsString`. Stable since 1.56.0.

Shrinks the capacity of the `OsString` with a lower bound.

The capacity will remain at least as large as both the length
and the supplied value.

If the current capacity is less than the lower limit, this is a no-op.

See the main `OsString` documentation information about encoding and capacity units.

### Examples

```rust
use std::ffi::OsString;

let mut s = OsString::from("foo");

s.reserve(100);
assert!(s.capacity() >= 100);

s.shrink_to(10);
assert!(s.capacity() >= 10);
s.shrink_to(0);
assert!(s.capacity() >= 3);
```

Source: [`os_str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/ffi/os_str.rs#L499).
