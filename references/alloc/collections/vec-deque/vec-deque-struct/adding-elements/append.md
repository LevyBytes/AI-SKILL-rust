# `VecDeque`: `append`

```rust
pub fn append(&mut self, other: &mut Self)
```

`impl<T, A: Allocator> VecDeque<T, A>`. Stable since 1.4.0.

Moves all the elements of `other` into `self`, leaving `other` empty.

## Panics

Panics if the new number of elements in self overflows a `usize`.

## Examples

```rust
use std::collections::VecDeque;

let mut buf: VecDeque<_> = [1, 2].into();
let mut buf2: VecDeque<_> = [3, 4].into();
buf.append(&mut buf2);
assert_eq!(buf, [1, 2, 3, 4]);
assert_eq!(buf2, []);
```

Source: [`vec_deque`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/vec_deque/mod.rs#L2786).
