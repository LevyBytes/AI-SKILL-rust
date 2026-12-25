# `slice`: `as_array` and `as_mut_array`

## `as_array`

```rust
#[must_use]
pub const fn as_array<const N: usize>(&self) -> Option<&[T; N]>
```

`impl<T> [T]`. Stable since 1.93.0; const since 1.93.0.

Gets a reference to the underlying array.

If `N` is not exactly equal to the length of `self`, then this method returns `None`.

## `as_mut_array`

```rust
#[must_use]
pub const fn as_mut_array<const N: usize>(&mut self) -> Option<&mut [T; N]>
```

`impl<T> [T]`. Stable since 1.93.0; const since 1.93.0.

Gets a mutable reference to the slice's underlying array.

If `N` is not exactly equal to the length of `self`, then this method returns `None`.

Source: [`slice`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/mod.rs#L855).
