# `std::os::unix::net::AncillaryError` enum

```rust
#[non_exhaustive]
pub enum AncillaryError {
    Unknown {
        cmsg_level: i32,
        cmsg_type: i32,
    },
}
```

`std::os::unix::net::AncillaryError`. Nightly-only: `unix_socket_ancillary_data`.

The error type which is returned from parsing the type a control message.

## Trait implementations

```rust
impl Debug for AncillaryError
```

Source: [`ancillary.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/net/ancillary.rs#L454).
