# `VecDeque`: conditional removal with `pop_front_if` and `pop_back_if`

## `pop_front_if`

```rust
pub fn pop_front_if(&mut self, predicate: impl FnOnce(&mut T) -> bool) -> Option<T>
```

`impl<T, A: Allocator> VecDeque<T, A>`. Stable since 1.93.0.

Removes and returns the first element from the deque if the predicate
returns `true`, or [`None`](../../../../../core/option/option-enum/option-enum.md) if the predicate returns false or the deque
is empty (the predicate will not be called in that case).

### Examples

```rust
use std::collections::VecDeque;

let mut deque: VecDeque<i32> = vec![0, 1, 2, 3, 4].into();
let pred = |x: &mut i32| *x % 2 == 0;

assert_eq!(deque.pop_front_if(pred), Some(0));
assert_eq!(deque, [1, 2, 3, 4]);
assert_eq!(deque.pop_front_if(pred), None);
```

## `pop_back_if`

```rust
pub fn pop_back_if(&mut self, predicate: impl FnOnce(&mut T) -> bool) -> Option<T>
```

`impl<T, A: Allocator> VecDeque<T, A>`. Stable since 1.93.0.

Removes and returns the last element from the deque if the predicate
returns `true`, or [`None`](../../../../../core/option/option-enum/option-enum.md) if the predicate returns false or the deque
is empty (the predicate will not be called in that case).

### Examples

```rust
use std::collections::VecDeque;

let mut deque: VecDeque<i32> = vec![0, 1, 2, 3, 4].into();
let pred = |x: &mut i32| *x % 2 == 0;

assert_eq!(deque.pop_back_if(pred), Some(4));
assert_eq!(deque, [0, 1, 2, 3]);
assert_eq!(deque.pop_back_if(pred), None);
```

Source: [`vec_deque`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/vec_deque/mod.rs#L2302).
