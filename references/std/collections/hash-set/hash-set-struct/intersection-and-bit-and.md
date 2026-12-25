# `HashSet`: `intersection` and the `BitAnd` operator

## `intersection`

```rust
pub fn intersection<'a>(
    &'a self,
    other: &'a HashSet<T, S, A>,
) -> Intersection<'a, T, S, A>
```

`impl<T, S, A> HashSet<T, S, A> where T: Eq + Hash, S: BuildHasher, A: Allocator`. Stable since 1.0.0.

Visits the values representing the intersection,
i.e., the values that are both in `self` and `other`.

When an equal element is present in `self` and `other`
then the resulting `Intersection` may yield references to
one or the other. This can be relevant if `T` contains fields which
are not compared by its `Eq` implementation, and may hold different
value between the two equal copies of `T` in the two sets.

### Examples

```rust
use std::collections::HashSet;
let a = HashSet::from([1, 2, 3]);
let b = HashSet::from([4, 2, 3, 4]);

// Print 2, 3 in arbitrary order.
for x in a.intersection(&b) {
    println!("{x}");
}

let intersection: HashSet<_> = a.intersection(&b).collect();
assert_eq!(intersection, [2, 3].iter().collect());
```

## `BitAnd<&HashSet<T, S>>` for `&HashSet<T, S>`

```rust
impl<T, S> BitAnd<&HashSet<T, S>> for &HashSet<T, S> where T: Eq + Hash + Clone, S: BuildHasher + Default {
    fn bitand(self, rhs: &HashSet<T, S>) -> HashSet<T, S>;
}
```

Stable since 1.0.0.

Returns the intersection of `self` and `rhs` as a new `HashSet<T, S>`.

### Examples

```rust
use std::collections::HashSet;

let a = HashSet::from([1, 2, 3]);
let b = HashSet::from([2, 3, 4]);

let set = &a & &b;

let mut i = 0;
let expected = [2, 3];
for x in &set {
    assert!(expected.contains(x));
    i += 1;
}
assert_eq!(i, expected.len());
```

Source: [`set.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/hash/set.rs#L752).
