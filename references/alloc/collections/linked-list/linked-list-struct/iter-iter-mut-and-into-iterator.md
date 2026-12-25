# `LinkedList`: iterating with `iter`, `iter_mut` and `IntoIterator`

## `iter`

```rust
pub fn iter(&self) -> Iter<'_, T>
```

`impl<T, A: Allocator> LinkedList<T, A>`. Stable since 1.0.0.

Provides a forward iterator.

### Examples

```rust
use std::collections::LinkedList;

let mut list: LinkedList<u32> = LinkedList::new();

list.push_back(0);
list.push_back(1);
list.push_back(2);

let mut iter = list.iter();
assert_eq!(iter.next(), Some(&0));
assert_eq!(iter.next(), Some(&1));
assert_eq!(iter.next(), Some(&2));
assert_eq!(iter.next(), None);
```

## `iter_mut`

```rust
pub fn iter_mut(&mut self) -> IterMut<'_, T>
```

`impl<T, A: Allocator> LinkedList<T, A>`. Stable since 1.0.0.

Provides a forward iterator with mutable references.

### Examples

```rust
use std::collections::LinkedList;

let mut list: LinkedList<u32> = LinkedList::new();

list.push_back(0);
list.push_back(1);
list.push_back(2);

for element in list.iter_mut() {
    *element += 10;
}

let mut iter = list.iter();
assert_eq!(iter.next(), Some(&10));
assert_eq!(iter.next(), Some(&11));
assert_eq!(iter.next(), Some(&12));
assert_eq!(iter.next(), None);
```

## `IntoIterator` for `LinkedList<T, A>`

```rust
impl<T, A: Allocator> IntoIterator for LinkedList<T, A> {
    fn into_iter(self) -> IntoIter<T, A>;
}
```

Stable since 1.0.0.

Consumes the list into an iterator yielding elements by value.

Source: [`linked_list.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/linked_list.rs#L551).
