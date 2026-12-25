# `[T]`: `into_vec`

```rust
pub fn into_vec<A>(self: Box<[T], A>) -> Vec<T, A>
where
    A: Allocator
```

`impl<T> [T]`. Stable since 1.0.0.

Converts `self` into a vector without clones or allocation.

The resulting vector can be converted back into a box via
`Vec<T>`'s `into_boxed_slice` method.

## Examples

```rust
let s: Box<[i32]> = Box::new([10, 40, 30]);
let x = s.into_vec();
// `s` cannot be used anymore because it has been converted into `x`.

assert_eq!(x, vec![10, 40, 30]);
```

Source: [`slice.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/slice.rs#L481).
