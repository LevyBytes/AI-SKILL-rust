# `std::net::Shutdown` enum

```rust
pub enum Shutdown {
    Read,
    Write,
    Both,
}
```

`std::net::Shutdown`. Stable since 1.0.0.

Possible values which can be passed to the [`TcpStream::shutdown`](tcp-stream-struct/shutdown.md) method.

## Variants

**`Read`**: The reading portion of the [`TcpStream`](tcp-stream-struct/tcp-stream-struct.md) should be shut down.

All currently blocked and future [reads](../../alloc/io/read-trait/read-trait.md) will return [`Ok(0)`](../../core/result/result-enum/result-enum.md).

**`Write`**: The writing portion of the [`TcpStream`](tcp-stream-struct/tcp-stream-struct.md) should be shut down.

All currently blocked and future [writes](../../core/io/write-trait/write-trait.md) will return an error.

**`Both`**: Both the reading and the writing portions of the [`TcpStream`](tcp-stream-struct/tcp-stream-struct.md) should be shut down.

See `Shutdown::Read` and `Shutdown::Write` for more information.

## Trait implementations

```rust
impl Copy for Shutdown
impl Clone for Shutdown
impl StructuralPartialEq for Shutdown
impl PartialEq for Shutdown
impl Eq for Shutdown
impl Debug for Shutdown
```

Source: [`net`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/net/mod.rs#L52).
