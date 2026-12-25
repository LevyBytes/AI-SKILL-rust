# `Vec`: removing at an index with `remove` and `try_remove`

## `remove`

```rust
pub fn remove(&mut self, index: usize) -> T
```

`impl<T, A: Allocator> Vec<T, A>`. Stable since 1.0.0.

Removes and returns the element at position `index` within the vector,
shifting all elements after it to the left.

Note: Because this shifts over the remaining elements, it has a
worst-case performance of *O*(*n*). If you don't need the order of elements
to be preserved, use [`swap_remove`](swap-remove.md) instead. If you'd like to remove
elements from the beginning of the `Vec`, consider using
[`VecDeque::pop_front`](../../../collections/vec-deque/vec-deque-struct/removing-elements/pop-front-and-pop-back.md#pop_front) instead.

### Panics

Panics if `index` is out of bounds.

### Examples

```rust
let mut v = vec!['a', 'b', 'c'];
assert_eq!(v.remove(1), 'b');
assert_eq!(v, ['a', 'c']);
```

## `try_remove`

```rust
pub fn try_remove(&mut self, index: usize) -> Option<T>
```

`impl<T, A: Allocator> Vec<T, A>`. Nightly-only: `vec_try_remove`.

Remove and return the element at position `index` within the vector,
shifting all elements after it to the left, or [`None`](../../../../core/option/option-enum/option-enum.md) if it does not
exist.

Note: Because this shifts over the remaining elements, it has a
worst-case performance of *O*(*n*). If you'd like to remove
elements from the beginning of the `Vec`, consider using
[`VecDeque::pop_front`](../../../collections/vec-deque/vec-deque-struct/removing-elements/pop-front-and-pop-back.md#pop_front) instead.

### Examples

```rust
#![feature(vec_try_remove)]
let mut v = vec![1, 2, 3];
assert_eq!(v.try_remove(0), Some(1));
assert_eq!(v.try_remove(2), None);
```

Source: [`vec`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/vec/mod.rs#L2322).
