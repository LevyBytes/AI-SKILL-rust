# `Read` for `&[u8]` and `Repeat`

## `Read` for `Repeat`

```rust
impl Read for Repeat {
    fn read_to_end(&mut self, _: &mut Vec<u8>) -> Result<usize>;
    fn read_to_string(&mut self, _: &mut String) -> Result<usize>;
}
```

Stable since 1.0.0.

### `read_to_end`

This function is not supported by `io::Repeat`, because there's no end of its data

### `read_to_string`

This function is not supported by `io::Repeat`, because there's no end of its data

## `Read` for `&[u8]`

```rust
impl Read for &[u8]
```

Stable since 1.0.0.

Read is implemented for `&[u8]` by copying from the slice.

Note that reading updates the slice to point to the yet unread part.
The slice will be empty when EOF is reached.

Source: [`util.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/io/util.rs#L88), [`impls.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/io/impls.rs).
