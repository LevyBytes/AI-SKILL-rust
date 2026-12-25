# Traits implemented by `never`

## Operator traits

```rust
impl Not for !
```

## Conversion traits

```rust
impl From<!> for TryFromIntError
impl<T: ?Sized> AsRef<T> for !
impl<T: ?Sized> AsMut<T> for !
impl From<!> for TryFromSliceError
```

## Comparison, cloning, hashing and marker traits

```rust
impl Clone for !
impl PartialEq for !
impl Eq for !
impl PartialOrd for !
impl Ord for !
impl Copy for !
impl Hash for !
```

## Formatting and error traits

```rust
impl Error for !
impl Debug for !
impl Display for !
```

Source: [`primitive_docs.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/primitive_docs.rs#L286).
