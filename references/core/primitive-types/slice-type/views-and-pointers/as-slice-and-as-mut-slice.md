# `slice`: `as_slice` and `as_mut_slice`

## `as_slice`

```rust
pub const fn as_slice(&self) -> &[T]
```

`impl<T> [T]`. Nightly-only: `str_as_str`.

Returns the same slice `&[T]`.

This method is redundant when used directly on `&[T]`, but
it helps dereferencing other "container" types to slices,
for example `Box<[T]>` or `Arc<[T]>`.

## `as_mut_slice`

```rust
pub const fn as_mut_slice(&mut self) -> &mut [T]
```

`impl<T> [T]`. Nightly-only: `str_as_str`.

Returns the same slice `&mut [T]`.

This method is redundant when used directly on `&mut [T]`, but
it helps dereferencing other "container" types to slices,
for example `Box<[T]>` or `MutexGuard<[T]>`.

Source: [`slice`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/slice/mod.rs#L5365).
