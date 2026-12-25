# `std::os::unix::net`: `Messages`, `AncillaryData`, `ScmRights`, `ScmCredentials` and `SocketCred`

## `Messages` struct

```rust
#[must_use = "iterators are lazy and do nothing unless consumed"]
pub struct Messages<'a> { /* private fields */ }
```

`std::os::unix::net::Messages`. Nightly-only: `unix_socket_ancillary_data`.

This struct is used to iterate through the control messages.

### Trait implementations

```rust
impl<'a> Iterator for Messages<'a>
```

## `AncillaryData` enum

```rust
pub enum AncillaryData<'a> {
    ScmRights(ScmRights<'a>),
    ScmCredentials(ScmCredentials<'a>),
}
```

`std::os::unix::net::AncillaryData`. Nightly-only: `unix_socket_ancillary_data`.

This enum represent one control message of variable type.

## `ScmRights` struct

```rust
pub struct ScmRights<'a>(/* private fields */);
```

`std::os::unix::net::ScmRights`. Nightly-only: `unix_socket_ancillary_data`.

This control message contains file descriptors.

The level is equal to `SOL_SOCKET` and the type is equal to `SCM_RIGHTS`.

### Trait implementations

```rust
impl<'a> Iterator for ScmRights<'a>
```

## `ScmCredentials` struct

```rust
pub struct ScmCredentials<'a>(/* private fields */);
```

`std::os::unix::net::ScmCredentials`. Nightly-only: `unix_socket_ancillary_data`.

### Trait implementations

```rust
impl<'a> Iterator for ScmCredentials<'a>
```

## `SocketCred` struct

```rust
pub struct SocketCred(/* private fields */);
```

`std::os::unix::net::SocketCred`. Nightly-only: `unix_socket_ancillary_data`.

### Trait implementations

```rust
impl Clone for SocketCred
```

Source: [`ancillary.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/net/ancillary.rs#L537).
