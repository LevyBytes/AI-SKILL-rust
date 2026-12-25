# `VecDeque`: `make_contiguous`

```rust
pub fn make_contiguous(&mut self) -> &mut [T]
```

`impl<T, A: Allocator> VecDeque<T, A>`. Stable since 1.48.0.

Rearranges the internal storage of this deque so it is one contiguous
slice, which is then returned.

This method does not allocate and does not change the order of the
inserted elements. As it returns a mutable slice, this can be used to
sort a deque.

Once the internal storage is contiguous, the [`as_slices`](as-slices-and-as-mut-slices.md#as_slices) and
[`as_mut_slices`](as-slices-and-as-mut-slices.md#as_mut_slices) methods will return the entire contents of the
deque in a single slice.

## Examples

Sorting the content of a deque.

```rust
use std::collections::VecDeque;

let mut buf = VecDeque::with_capacity(15);

buf.push_back(2);
buf.push_back(1);
buf.push_front(3);

// sorting the deque
buf.make_contiguous().sort();
assert_eq!(buf.as_slices(), (&[1, 2, 3] as &[_], &[] as &[_]));

// sorting it in reverse order
buf.make_contiguous().sort_by(|a, b| b.cmp(a));
assert_eq!(buf.as_slices(), (&[3, 2, 1] as &[_], &[] as &[_]));
```

Getting immutable access to the contiguous slice.

```rust
use std::collections::VecDeque;

let mut buf = VecDeque::new();

buf.push_back(2);
buf.push_back(1);
buf.push_front(3);

buf.make_contiguous();
if let (slice, &[]) = buf.as_slices() {
    // we can now be sure that `slice` contains all elements of the deque,
    // while still having immutable access to `buf`.
    assert_eq!(buf.len(), slice.len());
    assert_eq!(slice, &[3, 2, 1] as &[_]);
}
```

Source: [`vec_deque`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/vec_deque/mod.rs#L3014).
