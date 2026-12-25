# `LinkedList`: `retain`

```rust
pub fn retain<F>(&mut self, f: F)
where
    F: FnMut(&mut T) -> bool,
```

`impl<T, A: Allocator> LinkedList<T, A>`. Nightly-only: `linked_list_retain`.

Retains only the elements specified by the predicate.

In other words, remove all elements `e` for which `f(&mut e)` returns false.
This method operates in place, visiting each element exactly once in the
original order, and preserves the order of the retained elements.

## Examples

```rust
#![feature(linked_list_retain)]
use std::collections::LinkedList;

let mut d = LinkedList::new();

d.push_front(1);
d.push_front(2);
d.push_front(3);

d.retain(|&mut x| x % 2 == 0);

assert_eq!(d.pop_front(), Some(2));
assert_eq!(d.pop_front(), None);
```

Because the elements are visited exactly once in the original order,
external state may be used to decide which elements to keep.

```rust
#![feature(linked_list_retain)]
use std::collections::LinkedList;

let mut d = LinkedList::new();

d.push_front(1);
d.push_front(2);
d.push_front(3);

let keep = [false, true, false];
let mut iter = keep.iter();
d.retain(|_| *iter.next().unwrap());
assert_eq!(d.pop_front(), Some(2));
assert_eq!(d.pop_front(), None);
```

Source: [`linked_list.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/linked_list.rs#L1136).
