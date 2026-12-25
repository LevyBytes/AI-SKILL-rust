# `[T]`: `repeat`

```rust
pub fn repeat(&self, n: usize) -> Vec<T>
where
    T: Copy
```

`impl<T> [T]`. Stable since 1.40.0.

Creates a vector by copying a slice `n` times.

## Panics

This function will panic if the capacity would overflow.

## Examples

```rust
assert_eq!([1, 2].repeat(3), vec![1, 2, 1, 2, 1, 2]);
```

A panic upon overflow:

```rust,should_panic
// this will panic at runtime
b"0123456789abcdef".repeat(usize::MAX);
```

Source: [`slice.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/slice.rs#L512).
