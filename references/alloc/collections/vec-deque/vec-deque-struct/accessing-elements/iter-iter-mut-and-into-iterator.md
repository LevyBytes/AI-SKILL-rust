# `VecDeque`: iterating with `iter`, `iter_mut` and `IntoIterator`

## `iter`

```rust
pub fn iter(&self) -> Iter<'_, T>
```

`impl<T, A: Allocator> VecDeque<T, A>`. Stable since 1.0.0.

Returns a front-to-back iterator.

### Examples

```rust
use std::collections::VecDeque;

let mut buf = VecDeque::new();
buf.push_back(5);
buf.push_back(3);
buf.push_back(4);
let b: &[_] = &[&5, &3, &4];
let c: Vec<&i32> = buf.iter().collect();
assert_eq!(&c[..], b);
```

## `iter_mut`

```rust
pub fn iter_mut(&mut self) -> IterMut<'_, T>
```

`impl<T, A: Allocator> VecDeque<T, A>`. Stable since 1.0.0.

Returns a front-to-back iterator that returns mutable references.

### Examples

```rust
use std::collections::VecDeque;

let mut buf = VecDeque::new();
buf.push_back(5);
buf.push_back(3);
buf.push_back(4);
for num in buf.iter_mut() {
    *num = *num - 2;
}
let b: &[_] = &[&mut 3, &mut 1, &mut 2];
assert_eq!(&buf.iter_mut().collect::<Vec<&mut i32>>()[..], b);
```

## `IntoIterator` for `VecDeque<T, A>`

```rust
impl<T, A: Allocator> IntoIterator for VecDeque<T, A> {
    fn into_iter(self) -> IntoIter<T, A>;
}
```

Stable since 1.0.0.

Consumes the deque into a front-to-back iterator yielding elements by
value.

Source: [`vec_deque`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/vec_deque/mod.rs#L1674).
