# `RangeBounds` trait with `start_bound` and `end_bound`

## `std::ops::RangeBounds` trait

```rust
pub trait RangeBounds<T: ?Sized>
```

`std::ops::RangeBounds`, also `core::ops::RangeBounds`.

Stable since 1.28.0; const is nightly-only: `const_range`.

`RangeBounds` is implemented by Rust's built-in range types, produced
by range syntax like `..`, `a..`, `..b`, `..=c`, `d..e`, or `f..=g`.

## `start_bound`

```rust
fn start_bound(&self) -> Bound<&T>
```

Required. Stable since 1.28.0; const is nightly-only: `const_range`.

Start index bound.

Returns the start value as a `Bound`.

### Examples

```rust
use std::ops::Bound::*;
use std::ops::RangeBounds;

assert_eq!((..10).start_bound(), Unbounded);
assert_eq!((3..10).start_bound(), Included(&3));
```

## `end_bound`

```rust
fn end_bound(&self) -> Bound<&T>
```

Required. Stable since 1.28.0; const is nightly-only: `const_range`.

End index bound.

Returns the end value as a `Bound`.

### Examples

```rust
use std::ops::Bound::*;
use std::ops::RangeBounds;

assert_eq!((3..).end_bound(), Unbounded);
assert_eq!((3..10).end_bound(), Excluded(&10));
```

Source: [`range.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/ops/range.rs#L838).
