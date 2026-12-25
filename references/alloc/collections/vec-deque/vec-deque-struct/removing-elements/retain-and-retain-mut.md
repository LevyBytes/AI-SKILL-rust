# `VecDeque`: filtering in place with `retain` and `retain_mut`

## `retain`

```rust
pub fn retain<F>(&mut self, f: F)
where
    F: FnMut(&T) -> bool,
```

`impl<T, A: Allocator> VecDeque<T, A>`. Stable since 1.4.0.

Retains only the elements specified by the predicate.

In other words, remove all elements `e` for which `f(&e)` returns false.
This method operates in place, visiting each element exactly once in the
original order, and preserves the order of the retained elements.

### Examples

```rust
use std::collections::VecDeque;

let mut buf = VecDeque::new();
buf.extend(1..5);
buf.retain(|&x| x % 2 == 0);
assert_eq!(buf, [2, 4]);
```

Because the elements are visited exactly once in the original order,
external state may be used to decide which elements to keep.

```rust
use std::collections::VecDeque;

let mut buf = VecDeque::new();
buf.extend(1..6);

let keep = [false, true, true, false, true];
let mut iter = keep.iter();
buf.retain(|_| *iter.next().unwrap());
assert_eq!(buf, [2, 3, 5]);
```

## `retain_mut`

```rust
pub fn retain_mut<F>(&mut self, f: F)
where
    F: FnMut(&mut T) -> bool,
```

`impl<T, A: Allocator> VecDeque<T, A>`. Stable since 1.61.0.

Retains only the elements specified by the predicate.

In other words, remove all elements `e` for which `f(&mut e)` returns false.
This method operates in place, visiting each element exactly once in the
original order, and preserves the order of the retained elements.

### Examples

```rust
use std::collections::VecDeque;

let mut buf = VecDeque::new();
buf.extend(1..5);
buf.retain_mut(|x| if *x % 2 == 0 {
    *x += 1;
    true
} else {
    false
});
assert_eq!(buf, [3, 5]);
```

Source: [`vec_deque`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/collections/vec_deque/mod.rs#L2842).
