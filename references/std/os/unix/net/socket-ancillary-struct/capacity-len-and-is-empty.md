# `SocketAncillary`: `capacity`, `len` and `is_empty`

## `capacity`

```rust
#[must_use]
pub fn capacity(&self) -> usize
```

`impl<'a> SocketAncillary<'a>`. Nightly-only: `unix_socket_ancillary_data`.

Returns the capacity of the buffer.

## `is_empty`

```rust
#[must_use]
pub fn is_empty(&self) -> bool
```

`impl<'a> SocketAncillary<'a>`. Nightly-only: `unix_socket_ancillary_data`.

Returns `true` if the ancillary data is empty.

## `len`

```rust
#[must_use]
pub fn len(&self) -> usize
```

`impl<'a> SocketAncillary<'a>`. Nightly-only: `unix_socket_ancillary_data`.

Returns the number of used bytes.

Source: [`ancillary.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/net/ancillary.rs#L648).
