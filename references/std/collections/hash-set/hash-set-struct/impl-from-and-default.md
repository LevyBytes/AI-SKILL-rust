# `HashSet`: `From` an array and `Default`

## `From<[T; N]>` for `HashSet<T, RandomState>`

```rust
impl<T, const N: usize> From<[T; N]> for HashSet<T, RandomState> where T: Eq + Hash {
    fn from(arr: [T; N]) -> Self;
}
```

Stable since 1.56.0.

Converts a `[T; N]` into a `HashSet<T>`.

If the array contains any equal values,
all but one will be dropped.

### Examples

```rust
use std::collections::HashSet;

let set1 = HashSet::from([1, 2, 3, 4]);
let set2: HashSet<_> = [1, 2, 3, 4].into();
assert_eq!(set1, set2);
```

## `Default` for `HashSet<T, S>`

```rust
impl<T, S> Default for HashSet<T, S> where S: Default {
    fn default() -> HashSet<T, S>;
}
```

Stable since 1.0.0; const is nightly-only: `const_default`.

Creates an empty `HashSet<T, S>` with the `Default` value for the hasher.

Source: [`set.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/hash/set.rs#L1208).
