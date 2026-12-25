# `HashSet`: `difference` and the `Sub` operator

## `difference`

```rust
pub fn difference<'a>(&'a self, other: &'a HashSet<T, S, A>) -> Difference<'a, T, S, A>
```

`impl<T, S, A> HashSet<T, S, A> where T: Eq + Hash, S: BuildHasher, A: Allocator`. Stable since 1.0.0.

Visits the values representing the difference,
i.e., the values that are in `self` but not in `other`.

### Examples

```rust
use std::collections::HashSet;
let a = HashSet::from([1, 2, 3]);
let b = HashSet::from([4, 2, 3, 4]);

// Can be seen as `a - b`.
for x in a.difference(&b) {
    println!("{x}"); // Print 1
}

let diff: HashSet<_> = a.difference(&b).collect();
assert_eq!(diff, [1].iter().collect());

// Note that difference is not symmetric,
// and `b - a` means something else:
let diff: HashSet<_> = b.difference(&a).collect();
assert_eq!(diff, [4].iter().collect());
```

## `Sub<&HashSet<T, S>>` for `&HashSet<T, S>`

```rust
impl<T, S> Sub<&HashSet<T, S>> for &HashSet<T, S> where T: Eq + Hash + Clone, S: BuildHasher + Default {
    fn sub(self, rhs: &HashSet<T, S>) -> HashSet<T, S>;
}
```

Stable since 1.0.0.

Returns the difference of `self` and `rhs` as a new `HashSet<T, S>`.

### Examples

```rust
use std::collections::HashSet;

let a = HashSet::from([1, 2, 3]);
let b = HashSet::from([3, 4, 5]);

let set = &a - &b;

let mut i = 0;
let expected = [1, 2];
for x in &set {
    assert!(expected.contains(x));
    i += 1;
}
assert_eq!(i, expected.len());
```

Source: [`set.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/collections/hash/set.rs#L690).
