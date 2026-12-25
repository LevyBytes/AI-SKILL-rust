# `std::net`: `Incoming` and `IntoIncoming` structs

## `IntoIncoming` struct

```rust
pub struct IntoIncoming { /* private fields */ }
```

`std::net::IntoIncoming`. Nightly-only: `tcplistener_into_incoming`.

An iterator that infinitely [`accept`](tcp-listener-struct/accept.md)s connections on a [`TcpListener`](tcp-listener-struct/tcp-listener-struct.md).

This `struct` is created by the [`TcpListener::into_incoming`](tcp-listener-struct/incoming-and-into-incoming.md#into_incoming) method.
See its documentation for more.

### Trait implementations

```rust
impl Debug for IntoIncoming
impl Iterator for IntoIncoming
impl FusedIterator for IntoIncoming
```

## `Incoming` struct

```rust
#[must_use = "iterators are lazy and do nothing unless consumed"]
pub struct Incoming<'a> { /* private fields */ }
```

`std::net::Incoming`. Stable since 1.0.0.

An iterator that infinitely [`accept`](tcp-listener-struct/accept.md)s connections on a [`TcpListener`](tcp-listener-struct/tcp-listener-struct.md).

This `struct` is created by the [`TcpListener::incoming`](tcp-listener-struct/incoming-and-into-incoming.md#incoming) method.
See its documentation for more.

### Trait implementations

```rust
impl<'a> Debug for Incoming<'a>
impl<'a> Iterator for Incoming<'a>
impl FusedIterator for Incoming<'_>
```

Source: [`tcp.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/net/tcp.rs#L122).
