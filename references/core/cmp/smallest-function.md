# `std::cmp::smallest` function

```rust
#[must_use]
pub const fn smallest<T: Ord>(v1: T, …: impl SmallestArgs<T>) -> T
```

`std::cmp::smallest`, also `core::cmp::smallest`. Nightly-only: `cmp_splat`; const is nightly-only: `cmp_splat`.

Compares and returns the minimum of the provided values.

Returns the first argument if the comparison determines them to be equal.

Internally uses [`Ord::min`](ord-trait/max-and-min.md#min).

## Examples

```rust
#![feature(cmp_splat)]
use std::cmp;

assert_eq!(cmp::smallest(1), 1);
assert_eq!(cmp::smallest(1, 2), 1);
assert_eq!(cmp::smallest(3, 2, 1), 1);
assert_eq!(cmp::smallest(1, 2, 3, 4), 1);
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

assert_eq!(cmp::smallest(Equal("v1"), Equal("v2")).0, "v1");
```

## Stability

This function is added in its current form as an experiment in variadic functions.
In a future iteration of the feature, this function may be removed in favour of
making [`min`](min-function.md) itself variadic instead.

Source: [`cmp.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cmp.rs#L2037).
