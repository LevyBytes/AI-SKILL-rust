# Traits implemented by `Result`

## Operator traits

```rust
impl<T, E> Try for Result<T, E>
impl<T, E, F: From<E>> FromResidual<Result<!, E>> for Result<T, F>
impl<T, E, F: From<E>> FromResidual<Yeet<E>> for Result<T, F>
impl<T, E> Residual<T> for Result<!, E>
impl<T, E, F: From<E>> FromResidual<Result<!, E>> for Poll<Result<T, F>>
impl<T, E, F: From<E>> FromResidual<Result<!, E>> for Poll<Option<Result<T, F>>>
```

## Comparison, cloning, hashing and marker traits

```rust
impl<T: PartialEq, E: PartialEq> StructuralPartialEq for Result<T, E>
impl<T: PartialEq, E: PartialEq> PartialEq for Result<T, E>
impl<T: PartialOrd, E: PartialOrd> PartialOrd for Result<T, E>
impl<T: Eq, E: Eq> Eq for Result<T, E>
impl<T: Ord, E: Ord> Ord for Result<T, E>
impl<T: Copy, E: Copy> Copy for Result<T, E>
impl<T: Hash, E: Hash> Hash for Result<T, E>
impl<T, E> Clone for Result<T, E> where T: Clone, E: Clone
impl<T, E> UseCloned for Result<T, E> where T: UseCloned, E: UseCloned
```

## Formatting and error traits

```rust
impl<T: Debug, E: Debug> Debug for Result<T, E>
```

## Iterator traits

```rust
impl<T, U, E> Sum<Result<U, E>> for Result<T, E> where T: Sum<U>
impl<T, U, E> Product<Result<U, E>> for Result<T, E> where T: Product<U>
impl<T, E> IntoIterator for Result<T, E>
impl<'a, T, E> IntoIterator for &'a Result<T, E>
impl<'a, T, E> IntoIterator for &'a mut Result<T, E>
impl<T, E, V: FromIterator<T>> FromIterator<Result<T, E>> for Result<V, E>
```

## Other traits

```rust
impl<T: CloneFromCell, E: CloneFromCell> CloneFromCell for Result<T, E>
```

Source: [`result.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/result.rs#L558).
