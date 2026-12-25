# `HashSet`: `union` and the `BitOr` operator

## `union`

```rust
pub fn union<'a>(&'a self, other: &'a HashSet<T, S, A>) -> Union<'a, T, S, A>
```

`impl<T, S, A> HashSet<T, S, A> where T: Eq + Hash, S: BuildHasher, A: Allocator`. Stable since 1.0.0.

Visits the values representing the union,
i.e., all the values in `self` or `other`, without duplicates.

### Examples

```rust
use std::collections::HashSet;
let a = HashSet::from([1, 2, 3]);
let b = HashSet::from([4, 2, 3, 4]);

// Print 1, 2, 3, 4 in arbitrary order.
for x in a.union(&b) {
    println!("{x}");
}

let union: HashSet<_> = a.union(&b).collect();
assert_eq!(union, [1, 2, 3, 4].iter().collect());
```

## `BitOr<&HashSet<T, S>>` for `&HashSet<T, S>`

```rust
impl<T, S> BitOr<&HashSet<T, S>> for &HashSet<T, S> where T: Eq + Hash + Clone, S: BuildHasher + Default {
    fn bitor(self, rhs: &HashSet<T, S>) -> HashSet<T, S>;
}
```

Stable since 1.0.0.

Returns the union of `self` and `rhs` as a new `HashSet<T, S>`.

### Examples

```rust
use std::collections::HashSet;

let a = HashSet::from([1, 2, 3]);
let b = HashSet::from([3, 4, 5]);

let set = &a | &b;

let mut i = 0;
let expected = [1, 2, 3, 4, 5];
for x in &set {
    assert!(expected.contains(x));
    i += 1;
}
assert_eq!(i, expected.len());
```

Source: [`set.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/hash/set.rs#L781).
