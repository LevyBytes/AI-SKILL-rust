# `std::os::windows::io::BorrowedSocket` struct

```rust
#[repr(transparent)]
pub struct BorrowedSocket<'socket> { /* private fields */ }
```

`std::os::windows::io::BorrowedSocket`. Stable since 1.63.0.

A borrowed socket.

This has a lifetime parameter to tie it to the lifetime of something that
owns the socket.

This uses `repr(transparent)` and has the representation of a host socket,
so it can be used in FFI in places where a socket is passed as an argument,
it is not captured or consumed, and it never has the value
`INVALID_SOCKET`.

This type's `.to_owned()` implementation returns another `BorrowedSocket`
rather than an `OwnedSocket`. It just makes a trivial copy of the raw
socket, which is then borrowed under the same lifetime.

## `borrow_raw`

```rust
pub const unsafe fn borrow_raw(socket: RawSocket) -> Self
```

`impl BorrowedSocket<'_>`. Stable since 1.63.0; const since 1.63.0.

Returns a `BorrowedSocket` holding the given raw socket.

### Safety

The resource pointed to by `socket` must remain open for the duration of
the returned `BorrowedSocket`, and it must not have the value
`INVALID_SOCKET`.

## `try_clone_to_owned`

```rust
pub fn try_clone_to_owned(&self) -> Result<OwnedSocket>
```

`impl BorrowedSocket<'_>`. Stable since 1.63.0.

Creates a new `OwnedSocket` instance that shares the same underlying
object as the existing `BorrowedSocket` instance.

## Trait implementations

```rust
impl<'socket> Copy for BorrowedSocket<'socket>
impl<'socket> Clone for BorrowedSocket<'socket>
impl AsRawSocket for BorrowedSocket<'_>
impl Debug for BorrowedSocket<'_>
impl AsSocket for BorrowedSocket<'_>
```

Source: [`socket.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/windows/io/socket.rs#L33).
