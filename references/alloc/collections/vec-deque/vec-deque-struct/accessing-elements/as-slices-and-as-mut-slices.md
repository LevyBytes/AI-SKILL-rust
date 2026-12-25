# `VecDeque`: the contents as two slices with `as_slices` and `as_mut_slices`

## `as_slices`

```rust
pub fn as_slices(&self) -> (&[T], &[T])
```

`impl<T, A: Allocator> VecDeque<T, A>`. Stable since 1.5.0.

Returns a pair of slices which contain, in order, the contents of the
deque.

If [`make_contiguous`](make-contiguous.md) was previously called, all elements of the
deque will be in the first slice and the second slice will be empty.
Otherwise, the exact split point depends on implementation details
and is not guaranteed.

### Examples

```rust
use std::collections::VecDeque;

let mut deque = VecDeque::new();

deque.push_back(0);
deque.push_back(1);
deque.push_back(2);

let expected = [0, 1, 2];
let (front, back) = deque.as_slices();
assert_eq!(&expected[..front.len()], front);
assert_eq!(&expected[front.len()..], back);

deque.push_front(10);
deque.push_front(9);

let expected = [9, 10, 0, 1, 2];
let (front, back) = deque.as_slices();
assert_eq!(&expected[..front.len()], front);
assert_eq!(&expected[front.len()..], back);
```

## `as_mut_slices`

```rust
pub fn as_mut_slices(&mut self) -> (&mut [T], &mut [T])
```

`impl<T, A: Allocator> VecDeque<T, A>`. Stable since 1.5.0.

Returns a pair of slices which contain, in order, the contents of the
deque.

If [`make_contiguous`](make-contiguous.md) was previously called, all elements of the
deque will be in the first slice and the second slice will be empty.
Otherwise, the exact split point depends on implementation details
and is not guaranteed.

### Examples

```rust
use std::collections::VecDeque;

let mut deque = VecDeque::new();

deque.push_back(0);
deque.push_back(1);

deque.push_front(10);
deque.push_front(9);

// Since the split point is not guaranteed, we may need to update
// either slice.
let mut update_nth = |index: usize, val: u32| {
    let (front, back) = deque.as_mut_slices();
    if index > front.len() - 1 {
        back[index - front.len()] = val;
    } else {
        front[index] = val;
    }
};

update_nth(0, 42);
update_nth(2, 24);

let v: Vec<_> = deque.into();
assert_eq!(v, [42, 10, 24, 1]);
```

Source: [`vec_deque`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/vec_deque/mod.rs#L1738).
