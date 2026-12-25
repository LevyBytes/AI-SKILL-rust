# `BufWriter` implementations of `Seek`

```rust
impl<W: ?Sized + Write + Seek> Seek for BufWriter<W> {
    fn seek(&mut self, pos: SeekFrom) -> Result<u64>;
}
```

Stable since 1.0.0.

Seek to the offset, in bytes, in the underlying writer.

Seeking always writes out the internal buffer before seeking.

Source: [`bufwriter.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/alloc/src/io/buffered/bufwriter.rs#L700).
