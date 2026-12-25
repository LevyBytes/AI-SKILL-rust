# `VecDeque<u8>`: I/O through `Read`, `BufRead` and `Write`

## `Read` for `VecDeque<u8, A>`

```rust
impl<A: Allocator> Read for VecDeque<u8, A> {
    fn read(&mut self, buf: &mut [u8]) -> Result<usize>;
}
```

Stable since 1.63.0.

Read is implemented for `VecDeque<u8>` by consuming bytes from the front of the `VecDeque`.

### `read`

Fill `buf` with the contents of the "front" slice as returned by
[`as_slices`](accessing-elements/as-slices-and-as-mut-slices.md#as_slices). If the contained byte slices of the `VecDeque` are
discontiguous, multiple calls to `read` will be needed to read the entire content.

## `BufRead` for `VecDeque<u8, A>`

```rust
impl<A: Allocator> BufRead for VecDeque<u8, A> {
    fn fill_buf(&mut self) -> Result<&[u8]>;
}
```

Stable since 1.75.0.

BufRead is implemented for `VecDeque<u8>` by reading bytes from the front of the `VecDeque`.

### `fill_buf`

Returns the contents of the "front" slice as returned by
[`as_slices`](accessing-elements/as-slices-and-as-mut-slices.md#as_slices). If the contained byte slices of the `VecDeque` are
discontiguous, multiple calls to `fill_buf` will be needed to read the entire content.

## `Write` for `VecDeque<u8, A>`

```rust
impl<A: Allocator> Write for VecDeque<u8, A>
```

Stable since 1.63.0.

Write is implemented for `VecDeque<u8>` by appending to the `VecDeque`, growing it as needed.

Source: [`impls.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/io/impls.rs#L453).
