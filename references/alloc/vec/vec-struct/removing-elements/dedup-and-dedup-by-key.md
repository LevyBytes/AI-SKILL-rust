# `Vec`: dropping consecutive duplicates with `dedup` and `dedup_by_key`

## `dedup_by_key`

```rust
pub fn dedup_by_key<F, K>(&mut self, key: F)
where
    F: FnMut(&mut T) -> K,
    K: PartialEq,
```

`impl<T, A: Allocator> Vec<T, A>`. Stable since 1.16.0.

Removes all but the first of consecutive elements in the vector that resolve to the same
key.

If the vector is sorted, this removes all duplicates.

### Examples

```rust
let mut vec = vec![10, 20, 21, 30, 20];

vec.dedup_by_key(|i| *i / 10);

assert_eq!(vec, [10, 20, 30, 20]);
```

## `dedup`

```rust
pub fn dedup(&mut self)
```

`impl<T: PartialEq, A: Allocator> Vec<T, A>`. Stable since 1.0.0.

Removes consecutive repeated elements in the vector according to the
[`PartialEq`](../../../../core/cmp/partial-eq-trait/partial-eq-trait.md) trait implementation.

If the vector is sorted, this removes all duplicates.

### Examples

```rust
let mut vec = vec![1, 2, 2, 3, 2];

vec.dedup();

assert_eq!(vec, [1, 2, 3, 2]);
```

Source: [`vec`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/vec/mod.rs#L2559).
