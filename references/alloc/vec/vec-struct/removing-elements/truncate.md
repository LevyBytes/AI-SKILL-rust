# `Vec`: `truncate`

```rust
pub fn truncate(&mut self, len: usize)
```

`impl<T, A: Allocator> Vec<T, A>`. Stable since 1.0.0.

Shortens the vector, keeping the first `len` elements and dropping
the rest.

If `len` is greater or equal to the vector's current length, this has
no effect.

The [`drain`](drain.md) method can emulate `truncate`, but causes the excess
elements to be returned instead of dropped.

Note that this method has no effect on the allocated capacity
of the vector.

## Examples

Truncating a five element vector to two elements:

```rust
let mut vec = vec![1, 2, 3, 4, 5];
vec.truncate(2);
assert_eq!(vec, [1, 2]);
```

No truncation occurs when `len` is greater than the vector's current
length:

```rust
let mut vec = vec![1, 2, 3];
vec.truncate(8);
assert_eq!(vec, [1, 2, 3]);
```

Truncating when `len == 0` is equivalent to calling the [`clear`](clear.md)
method.

```rust
let mut vec = vec![1, 2, 3];
vec.truncate(0);
assert_eq!(vec, []);
```

Source: [`vec`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/vec/mod.rs#L1728).
