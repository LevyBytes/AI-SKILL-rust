# `Vec`: appending one element with `push` and `push_mut`

## `push`

```rust
pub fn push(&mut self, value: T)
```

`impl<T, A: Allocator> Vec<T, A>`. Stable since 1.0.0; const is nightly-only: `const_heap`.

Appends an element to the back of a collection.

### Panics

Panics if the new capacity exceeds `isize::MAX` _bytes_.

### Examples

```rust
let mut vec = vec![1, 2];
vec.push(3);
assert_eq!(vec, [1, 2, 3]);
```

### Time complexity

Takes amortized *O*(1) time. If the vector's length would exceed its
capacity after the push, *O*(*capacity*) time is taken to copy the
vector's elements to a larger allocation. This expensive operation is
offset by the *capacity* *O*(1) insertions it allows.

## `push_mut`

```rust
#[must_use = "if you don't need a reference to the value, use `Vec::push` instead"]
pub fn push_mut(&mut self, value: T) -> &mut T
```

`impl<T, A: Allocator> Vec<T, A>`. Stable since 1.95.0; const is nightly-only: `const_heap`.

Appends an element to the back of a collection, returning a reference to it.

### Panics

Panics if the new capacity exceeds `isize::MAX` _bytes_.

### Examples

```rust
let mut vec = vec![1, 2];
let last = vec.push_mut(3);
assert_eq!(*last, 3);
assert_eq!(vec, [1, 2, 3]);

let last = vec.push_mut(3);
*last += 1;
assert_eq!(vec, [1, 2, 3, 4]);
```

### Time complexity

Takes amortized *O*(1) time. If the vector's length would exceed its
capacity after the push, *O*(*capacity*) time is taken to copy the
vector's elements to a larger allocation. This expensive operation is
offset by the *capacity* *O*(1) insertions it allows.

Source: [`vec`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/vec/mod.rs#L962).
