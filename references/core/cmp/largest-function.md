# `std::cmp::largest` function

```rust
#[must_use]
pub const fn largest<T: Ord>(v1: T, …: impl LargestArgs<T>) -> T
```

`std::cmp::largest`, also `core::cmp::largest`. Nightly-only: `cmp_splat`; const is nightly-only: `cmp_splat`.

Compares and returns the maximum of the provided values.

Returns the last argument if the comparison determines them to be equal.

Internally uses [`Ord::max`](ord-trait/max-and-min.md#max).

## Examples

```rust
#![feature(cmp_splat)]
use std::cmp;

assert_eq!(cmp::largest(1), 1);
assert_eq!(cmp::largest(1, 2), 2);
assert_eq!(cmp::largest(3, 2, 1), 3);
assert_eq!(cmp::largest(1, 2, 3, 4), 4);
```

```rust
#![feature(cmp_splat)]
use std::cmp::{self, Ordering};

#[derive(Eq)]
struct Equal(&'static str);

impl PartialEq for Equal {
    fn eq(&self, other: &Self) -> bool { true }
}
impl PartialOrd for Equal {
    fn partial_cmp(&self, other: &Self) -> Option<Ordering> { Some(Ordering::Equal) }
}
impl Ord for Equal {
    fn cmp(&self, other: &Self) -> Ordering { Ordering::Equal }
}

assert_eq!(cmp::largest(Equal("v1"), Equal("v2")).0, "v2");
```

## Stability

This function is added in its current form as an experiment in variadic functions.
In a future iteration of the feature, this function may be removed in favour of
making [`max`](max-function.md) itself variadic instead.

Source: [`cmp.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cmp.rs#L2120).
