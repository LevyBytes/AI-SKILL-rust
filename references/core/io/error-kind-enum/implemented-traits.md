# Traits implemented by `ErrorKind`

## Conversion traits

```rust
impl From<ErrorKind> for Error
```

## Comparison, cloning, hashing and marker traits

```rust
impl Clone for ErrorKind
impl Copy for ErrorKind
impl Eq for ErrorKind
impl Hash for ErrorKind
impl Ord for ErrorKind
impl StructuralPartialEq for ErrorKind
impl PartialEq for ErrorKind
impl PartialOrd for ErrorKind
```

## Formatting and error traits

```rust
impl Debug for ErrorKind
impl Display for ErrorKind
```

Source: [`error.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/io/error.rs#L769).
