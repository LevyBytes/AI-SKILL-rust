# `VecDeque`: repeating a range with `extend_from_within` and `prepend_from_within`

## `extend_from_within`

```rust
pub fn extend_from_within<R>(&mut self, src: R)
where
    R: RangeBounds<usize>,
```

`impl<T: Clone, A: Allocator> VecDeque<T, A>`. Nightly-only: `deque_extend_front`.

Clones the elements at the range `src` and appends them to the end.

### Panics

Panics if the starting index is greater than the end index
or if either index is greater than the length of the vector.

### Examples

```rust
#![feature(deque_extend_front)]
use std::collections::VecDeque;

let mut characters = VecDeque::from(['a', 'b', 'c', 'd', 'e']);
characters.extend_from_within(2..);
assert_eq!(characters, ['a', 'b', 'c', 'd', 'e', 'c', 'd', 'e']);

let mut numbers = VecDeque::from([0, 1, 2, 3, 4]);
numbers.extend_from_within(..2);
assert_eq!(numbers, [0, 1, 2, 3, 4, 0, 1]);

let mut strings = VecDeque::from([String::from("hello"), String::from("world"), String::from("!")]);
strings.extend_from_within(1..=2);
assert_eq!(strings, ["hello", "world", "!", "world", "!"]);
```

## `prepend_from_within`

```rust
pub fn prepend_from_within<R>(&mut self, src: R)
where
    R: RangeBounds<usize>,
```

`impl<T: Clone, A: Allocator> VecDeque<T, A>`. Nightly-only: `deque_extend_front`.

Clones the elements at the range `src` and prepends them to the front.

### Panics

Panics if the starting index is greater than the end index
or if either index is greater than the length of the vector.

### Examples

```rust
#![feature(deque_extend_front)]
use std::collections::VecDeque;

let mut characters = VecDeque::from(['a', 'b', 'c', 'd', 'e']);
characters.prepend_from_within(2..);
assert_eq!(characters, ['c', 'd', 'e', 'a', 'b', 'c', 'd', 'e']);

let mut numbers = VecDeque::from([0, 1, 2, 3, 4]);
numbers.prepend_from_within(..2);
assert_eq!(numbers, [0, 1, 0, 1, 2, 3, 4]);

let mut strings = VecDeque::from([String::from("hello"), String::from("world"), String::from("!")]);
strings.prepend_from_within(1..=2);
assert_eq!(strings, ["world", "!", "hello", "world", "!"]);
```

Source: [`vec_deque`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/vec_deque/mod.rs#L3560).
