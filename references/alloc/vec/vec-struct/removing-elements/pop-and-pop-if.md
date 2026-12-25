# `Vec`: removing the last element with `pop` and `pop_if`

## `pop`

```rust
pub fn pop(&mut self) -> Option<T>
```

`impl<T, A: Allocator> Vec<T, A>`. Stable since 1.0.0.

Removes the last element from a vector and returns it, or [`None`](../../../../core/option/option-enum/option-enum.md) if it
is empty.

If you'd like to pop the first element, consider using
[`VecDeque::pop_front`](../../../collections/vec-deque/vec-deque-struct/removing-elements/pop-front-and-pop-back.md#pop_front) instead.

### Examples

```rust
let mut vec = vec![1, 2, 3];
assert_eq!(vec.pop(), Some(3));
assert_eq!(vec, [1, 2]);
```

### Time complexity

Takes *O*(1) time.

## `pop_if`

```rust
pub fn pop_if(&mut self, predicate: impl FnOnce(&mut T) -> bool) -> Option<T>
```

`impl<T, A: Allocator> Vec<T, A>`. Stable since 1.86.0.

Removes and returns the last element from a vector if the predicate
returns `true`, or [`None`](../../../../core/option/option-enum/option-enum.md) if the predicate returns false or the vector
is empty (the predicate will not be called in that case).

### Examples

```rust
let mut vec = vec![1, 2, 3, 4];
let pred = |x: &mut i32| *x % 2 == 0;

assert_eq!(vec.pop_if(pred), Some(4));
assert_eq!(vec, [1, 2, 3]);
assert_eq!(vec.pop_if(pred), None);
```

Source: [`vec`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/vec/mod.rs#L2816).
