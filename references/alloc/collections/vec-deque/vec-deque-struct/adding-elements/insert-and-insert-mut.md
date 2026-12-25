# `VecDeque`: inserting at an index with `insert` and `insert_mut`

## `insert`

```rust
pub fn insert(&mut self, index: usize, value: T)
```

`impl<T, A: Allocator> VecDeque<T, A>`. Stable since 1.5.0.

Inserts an element at `index` within the deque, shifting all elements
with indices greater than or equal to `index` towards the back.

Element at index 0 is the front of the queue.

### Panics

Panics if `index` is strictly greater than the deque's length.

### Examples

```rust
use std::collections::VecDeque;

let mut vec_deque = VecDeque::new();
vec_deque.push_back('a');
vec_deque.push_back('b');
vec_deque.push_back('c');
assert_eq!(vec_deque, &['a', 'b', 'c']);

vec_deque.insert(1, 'd');
assert_eq!(vec_deque, &['a', 'd', 'b', 'c']);

vec_deque.insert(4, 'e');
assert_eq!(vec_deque, &['a', 'd', 'b', 'c', 'e']);
```

## `insert_mut`

```rust
#[must_use = "if you don't need a reference to the value, use `VecDeque::insert` instead"]
pub fn insert_mut(&mut self, index: usize, value: T) -> &mut T
```

`impl<T, A: Allocator> VecDeque<T, A>`. Stable since 1.95.0.

Inserts an element at `index` within the deque, shifting all elements
with indices greater than or equal to `index` towards the back, and
returning a reference to it.

Element at index 0 is the front of the queue.

### Panics

Panics if `index` is strictly greater than the deque's length.

### Examples

```rust
use std::collections::VecDeque;

let mut vec_deque = VecDeque::from([1, 2, 3]);

let x = vec_deque.insert_mut(1, 5);
*x += 7;
assert_eq!(vec_deque, &[1, 12, 2, 3]);
```

Source: [`vec_deque`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/vec_deque/mod.rs#L2584).
