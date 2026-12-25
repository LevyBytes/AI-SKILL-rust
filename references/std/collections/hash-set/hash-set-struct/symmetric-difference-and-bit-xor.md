# `HashSet`: `symmetric_difference` and the `BitXor` operator

## `symmetric_difference`

```rust
pub fn symmetric_difference<'a>(
    &'a self,
    other: &'a HashSet<T, S, A>,
) -> SymmetricDifference<'a, T, S, A>
```

`impl<T, S, A> HashSet<T, S, A> where T: Eq + Hash, S: BuildHasher, A: Allocator`. Stable since 1.0.0.

Visits the values representing the symmetric difference,
i.e., the values that are in `self` or in `other` but not in both.

### Examples

```rust
use std::collections::HashSet;
let a = HashSet::from([1, 2, 3]);
let b = HashSet::from([4, 2, 3, 4]);

// Print 1, 4 in arbitrary order.
for x in a.symmetric_difference(&b) {
    println!("{x}");
}

let diff1: HashSet<_> = a.symmetric_difference(&b).collect();
let diff2: HashSet<_> = b.symmetric_difference(&a).collect();

assert_eq!(diff1, diff2);
assert_eq!(diff1, [1, 4].iter().collect());
```

## `BitXor<&HashSet<T, S>>` for `&HashSet<T, S>`

```rust
impl<T, S> BitXor<&HashSet<T, S>> for &HashSet<T, S> where T: Eq + Hash + Clone, S: BuildHasher + Default {
    fn bitxor(self, rhs: &HashSet<T, S>) -> HashSet<T, S>;
}
```

Stable since 1.0.0.

Returns the symmetric difference of `self` and `rhs` as a new `HashSet<T, S>`.

### Examples

```rust
use std::collections::HashSet;

let a = HashSet::from([1, 2, 3]);
let b = HashSet::from([3, 4, 5]);

let set = &a ^ &b;

let mut i = 0;
let expected = [1, 2, 4, 5];
for x in &set {
    assert!(expected.contains(x));
    i += 1;
}
assert_eq!(i, expected.len());
```

Source: [`set.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/hash/set.rs#L718).
