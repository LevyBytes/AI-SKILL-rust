# `array::IntoIter`: `as_slice` and `as_mut_slice`

## `as_slice`

```rust
pub fn as_slice(&self) -> &[T]
```

`impl<T, const N: usize> IntoIter<T, N>`. Stable since 1.51.0.

Returns an immutable slice of all elements that have not been yielded
yet.

## `as_mut_slice`

```rust
pub fn as_mut_slice(&mut self) -> &mut [T]
```

`impl<T, const N: usize> IntoIter<T, N>`. Stable since 1.51.0; const is nightly-only: `const_iter`.

Returns a mutable slice of all elements that have not been yielded yet.

Source: [`iter.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/array/iter.rs#L220).
