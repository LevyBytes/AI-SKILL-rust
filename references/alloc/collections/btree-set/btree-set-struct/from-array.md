# `BTreeSet`: building a set from an array

```rust
impl<T: Ord, const N: usize> From<[T; N]> for BTreeSet<T> {
    fn from(arr: [T; N]) -> Self;
}
```

Stable since 1.56.0.

Converts a `[T; N]` into a `BTreeSet<T>`.

If the array contains any equal values,
all but one will be dropped.

## Examples

```rust
use std::collections::BTreeSet;

let set1 = BTreeSet::from([1, 2, 3, 4]);
let set2: BTreeSet<_> = [1, 2, 3, 4].into();
assert_eq!(set1, set2);
```

Source: [`set.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/btree/set.rs#L1492).
