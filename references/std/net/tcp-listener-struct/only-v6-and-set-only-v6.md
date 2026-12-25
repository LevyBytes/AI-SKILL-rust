# `TcpListener`: `only_v6` and `set_only_v6`

## `set_only_v6`

```rust
pub fn set_only_v6(&self, only_v6: bool) -> Result<()>
```

`impl TcpListener`. Stable since 1.9.0. Deprecated since 1.16.0: this option can only be set before the socket is bound.

## `only_v6`

```rust
pub fn only_v6(&self) -> Result<bool>
```

`impl TcpListener`. Stable since 1.9.0. Deprecated since 1.16.0: this option can only be set before the socket is bound.

Source: [`tcp.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/net/tcp.rs#L1038).
