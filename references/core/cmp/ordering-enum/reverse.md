# `Ordering`: `reverse`

```rust
#[must_use]
pub const fn reverse(self) -> Ordering
```

`impl Ordering`. Stable since 1.0.0; const since 1.48.0.

Reverses the `Ordering`.

* `Less` becomes `Greater`.
* `Greater` becomes `Less`.
* `Equal` becomes `Equal`.

## Examples

Basic behavior:

```rust
use std::cmp::Ordering;

assert_eq!(Ordering::Less.reverse(), Ordering::Greater);
assert_eq!(Ordering::Equal.reverse(), Ordering::Equal);
assert_eq!(Ordering::Greater.reverse(), Ordering::Less);
```

This method can be used to reverse a comparison:

```rust
let data: &mut [_] = &mut [2, 10, 5, 8];

// sort the array from largest to smallest.
data.sort_by(|a, b| a.cmp(b).reverse());

let b: &mut [_] = &mut [10, 8, 5, 2];
assert!(data == b);
```

Source: [`cmp.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cmp.rs#L590).
