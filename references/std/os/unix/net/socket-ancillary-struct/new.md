# `SocketAncillary`: `new`

```rust
pub fn new(buffer: &'a mut [u8]) -> Self
```

`impl<'a> SocketAncillary<'a>`. Nightly-only: `unix_socket_ancillary_data`.

Creates an ancillary data with the given buffer.

## Example

```rust,ignore
# #![allow(unused_mut)]
#![feature(unix_socket_ancillary_data)]
use std::os::unix::net::SocketAncillary;
let mut ancillary_buffer = [0; 128];
let mut ancillary = SocketAncillary::new(&mut ancillary_buffer[..]);
```

Source: [`ancillary.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/unix/net/ancillary.rs#L641).
