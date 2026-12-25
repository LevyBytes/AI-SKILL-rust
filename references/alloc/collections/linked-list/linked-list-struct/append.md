# `LinkedList`: `append`

```rust
pub fn append(&mut self, other: &mut Self)
```

`impl<T> LinkedList<T>`. Stable since 1.0.0.

Moves all elements from `other` to the end of the list.

This reuses all the nodes from `other` and moves them into `self`. After
this operation, `other` becomes empty.

This operation should compute in *O*(1) time and *O*(1) memory.

## Examples

```rust
use std::collections::LinkedList;

let mut list1 = LinkedList::new();
list1.push_back('a');

let mut list2 = LinkedList::new();
list2.push_back('b');
list2.push_back('c');

list1.append(&mut list2);

let mut iter = list1.iter();
assert_eq!(iter.next(), Some(&'a'));
assert_eq!(iter.next(), Some(&'b'));
assert_eq!(iter.next(), Some(&'c'));
assert!(iter.next().is_none());

assert!(list2.is_empty());
```

Source: [`linked_list.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/linked_list.rs#L492).
