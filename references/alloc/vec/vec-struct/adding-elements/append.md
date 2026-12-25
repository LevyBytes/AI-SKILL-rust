# `Vec`: `append`

```rust
pub fn append(&mut self, other: &mut Self)
```

`impl<T, A: Allocator> Vec<T, A>`. Stable since 1.4.0.

Moves all the elements of `other` into `self`, leaving `other` empty.

## Panics

Panics if the new capacity exceeds `isize::MAX` _bytes_.

## Examples

```rust
let mut vec = vec![1, 2, 3];
let mut vec2 = vec![4, 5, 6];
vec.append(&mut vec2);
assert_eq!(vec, [1, 2, 3, 4, 5, 6]);
assert_eq!(vec2, []);
```

Source: [`vec`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/vec/mod.rs#L2897).
