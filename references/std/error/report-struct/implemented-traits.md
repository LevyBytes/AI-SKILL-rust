# Traits implemented by `Report`

## Conversion traits

```rust
impl<E> From<E> for Report<E> where E: Error
```

## Formatting and error traits

```rust
impl<E> Display for Report<E> where E: Error
impl<E> Debug for Report<E> where Report<E>: Display
```

Source: [`error.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/error.rs#L221).
