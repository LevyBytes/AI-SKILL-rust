# `Iterator`: `partition_in_place` and `is_partitioned`

## `partition_in_place`

```rust
fn partition_in_place<'a, T: 'a, P>(self, predicate: P) -> usize
where
    Self: Sized + DoubleEndedIterator<Item = &'a mut T>,
    P: FnMut(&T) -> bool,
```

Provided. Nightly-only: `iter_partition_in_place`.

Reorders the elements of this iterator *in-place* according to the given predicate,
such that all those that return `true` precede all those that return `false`.
Returns the number of `true` elements found.

The relative order of partitioned items is not maintained.

### Current implementation

The current algorithm tries to find the first element for which the predicate evaluates
to false and the last element for which it evaluates to true, and repeatedly swaps them.

Time complexity: *O*(*n*)

See also [`is_partitioned()`](#is_partitioned) and [`partition()`](partition.md).

### Examples

```rust
#![feature(iter_partition_in_place)]

let mut a = [1, 2, 3, 4, 5, 6, 7];

// Partition in-place between evens and odds
let i = a.iter_mut().partition_in_place(|n| n % 2 == 0);

assert_eq!(i, 3);
assert!(a[..i].iter().all(|n| n % 2 == 0)); // evens
assert!(a[i..].iter().all(|n| n % 2 == 1)); // odds
```

## `is_partitioned`

```rust
fn is_partitioned<P>(self, predicate: P) -> bool
where
    Self: Sized,
    P: FnMut(Self::Item) -> bool,
```

Provided. Nightly-only: `iter_is_partitioned`.

Checks if the elements of this iterator are partitioned according to the given predicate,
such that all those that return `true` precede all those that return `false`.

See also [`partition()`](partition.md) and [`partition_in_place()`](#partition_in_place).

### Examples

```rust
#![feature(iter_is_partitioned)]

assert!("Iterator".chars().is_partitioned(char::is_uppercase));
assert!(!"IntoIterator".chars().is_partitioned(char::is_uppercase));
```

Source: [`iterator.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/iter/traits/iterator.rs#L2330).
