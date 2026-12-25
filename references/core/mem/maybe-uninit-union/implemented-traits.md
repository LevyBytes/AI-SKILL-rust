# Traits implemented by `MaybeUninit`

## Conversion traits

```rust
impl<T, const N: usize> From<[MaybeUninit<T>; N]> for MaybeUninit<[T; N]>
impl<T, const N: usize> AsRef<[MaybeUninit<T>; N]> for MaybeUninit<[T; N]>
impl<T, const N: usize> AsRef<[MaybeUninit<T>]> for MaybeUninit<[T; N]>
impl<T, const N: usize> AsMut<[MaybeUninit<T>; N]> for MaybeUninit<[T; N]>
impl<T, const N: usize> AsMut<[MaybeUninit<T>]> for MaybeUninit<[T; N]>
impl<T, const N: usize> From<MaybeUninit<[T; N]>> for [MaybeUninit<T>; N]
```

## Comparison, cloning, hashing and marker traits

```rust
impl<T: Copy> Copy for MaybeUninit<T>
impl<T: Copy> Clone for MaybeUninit<T>
```

## Formatting and error traits

```rust
impl<T> Debug for MaybeUninit<T>
```

Source: [`maybe_uninit.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/mem/maybe_uninit.rs#L355).
