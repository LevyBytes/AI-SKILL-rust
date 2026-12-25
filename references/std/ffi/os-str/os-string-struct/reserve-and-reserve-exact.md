# `OsString`: `reserve` and `reserve_exact`

## `reserve`

```rust
pub fn reserve(&mut self, additional: usize)
```

`impl OsString`. Stable since 1.9.0.

Reserves capacity for at least `additional` more capacity to be inserted
in the given `OsString`. Does nothing if the capacity is
already sufficient.

The collection may reserve more space to speculatively avoid frequent reallocations.

See the main `OsString` documentation information about encoding and capacity units.

### Examples

```rust
use std::ffi::OsString;

let mut s = OsString::new();
s.reserve(10);
assert!(s.capacity() >= 10);
```

## `reserve_exact`

```rust
pub fn reserve_exact(&mut self, additional: usize)
```

`impl OsString`. Stable since 1.9.0.

Reserves the minimum capacity for at least `additional` more capacity to
be inserted in the given `OsString`. Does nothing if the capacity is
already sufficient.

[The allocator may give more space than requested; when to prefer `reserve`](../../../../alloc/vec/vec-struct/capacity/reserve-and-reserve-exact.md#reserve_exact); [`reserve`](#reserve).

See the main `OsString` documentation information about encoding and capacity units.

### Examples

```rust
use std::ffi::OsString;

let mut s = OsString::new();
s.reserve_exact(10);
assert!(s.capacity() >= 10);
```

Source: [`os_str.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/ffi/os_str.rs#L366).
