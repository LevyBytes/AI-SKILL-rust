# `VecDeque`: adding many elements in front with `prepend` and `extend_front`

## `prepend`

```rust
pub fn prepend<I: IntoIterator<Item = T, IntoIter: DoubleEndedIterator>>(
    &mut self,
    other: I,
)
```

`impl<T, A: Allocator> VecDeque<T, A>`. Nightly-only: `deque_extend_front`.

Prepends all contents of the iterator to the front of the deque.
The order of the contents is preserved.

To get behavior like [`append`](append.md) where elements are moved
from the other collection to this one, use `self.prepend(other.drain(..))`.

### Examples

```rust
#![feature(deque_extend_front)]
use std::collections::VecDeque;

let mut deque = VecDeque::from([4, 5, 6]);
deque.prepend([1, 2, 3]);
assert_eq!(deque, [1, 2, 3, 4, 5, 6]);
```

Move values between collections like [`append`](append.md) does but prepend to the front:

```rust
#![feature(deque_extend_front)]
use std::collections::VecDeque;

let mut deque1 = VecDeque::from([4, 5, 6]);
let mut deque2 = VecDeque::from([1, 2, 3]);
deque1.prepend(deque2.drain(..));
assert_eq!(deque1, [1, 2, 3, 4, 5, 6]);
assert!(deque2.is_empty());
```

## `extend_front`

```rust
pub fn extend_front<I: IntoIterator<Item = T>>(&mut self, iter: I)
```

`impl<T, A: Allocator> VecDeque<T, A>`. Nightly-only: `deque_extend_front`.

Prepends all contents of the iterator to the front of the deque,
as if [`push_front`](push-front-and-push-front-mut.md#push_front) was called repeatedly with
the values yielded by the iterator.

### Examples

```rust
#![feature(deque_extend_front)]
use std::collections::VecDeque;

let mut deque = VecDeque::from([4, 5, 6]);
deque.extend_front([3, 2, 1]);
assert_eq!(deque, [1, 2, 3, 4, 5, 6]);
```

This behaves like [`push_front`](push-front-and-push-front-mut.md#push_front) was called repeatedly:

```rust
use std::collections::VecDeque;

let mut deque = VecDeque::from([4, 5, 6]);
for v in [3, 2, 1] {
    deque.push_front(v);
}
assert_eq!(deque, [1, 2, 3, 4, 5, 6]);
```

Source: [`vec_deque`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/vec_deque/mod.rs#L2445).
