# Traits implemented by `Cell`

## Operator traits

```rust
impl<T: CoerceUnsized<U>, U> CoerceUnsized<Cell<U>> for Cell<T>
impl<T: DispatchFromDyn<U>, U> DispatchFromDyn<Cell<U>> for Cell<T>
```

## Conversion traits

```rust
impl<T> From<T> for Cell<T>
impl<T, const N: usize> AsRef<[Cell<T>; N]> for Cell<[T; N]>
impl<T, const N: usize> AsRef<[Cell<T>]> for Cell<[T; N]>
impl<T> AsRef<[Cell<T>]> for Cell<[T]>
```

## Comparison, cloning, hashing and marker traits

```rust
impl<T> Send for Cell<T> where T: Send + ?Sized
impl<T: ?Sized> !Sync for Cell<T>
impl<T: Copy> Clone for Cell<T>
impl<T: Default> Default for Cell<T>
impl<T: PartialEq + Copy> PartialEq for Cell<T>
impl<T: Eq + Copy> Eq for Cell<T>
impl<T: PartialOrd + Copy> PartialOrd for Cell<T>
impl<T: Ord + Copy> Ord for Cell<T>
```

## Formatting and error traits

```rust
impl<T: Copy + Debug> Debug for Cell<T>
```

Source: [`cell.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/cell.rs#L315).
