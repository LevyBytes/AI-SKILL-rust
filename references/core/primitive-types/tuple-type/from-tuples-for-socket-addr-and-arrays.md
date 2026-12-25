# `tuple`: `From<(I, u16)>` for `SocketAddr`, and `From` between tuples and arrays

## `From<(I, u16)>` for `SocketAddr`

```rust
impl<I: Into<IpAddr>> From<(I, u16)> for SocketAddr {
    fn from(pieces: (I, u16)) -> SocketAddr;
}
```

Stable since 1.17.0; const is nightly-only: `const_convert`.

Converts a tuple struct (Into<[`IpAddr`](../../net/ip-addr-enum/ip-addr-enum.md)>, `u16`) into a [`SocketAddr`](../../net/socket-addr-enum/socket-addr-enum.md).

This conversion creates a [`SocketAddr::V4`](../../net/socket-addr-enum/socket-addr-enum.md) for an [`IpAddr::V4`](../../net/ip-addr-enum/ip-addr-enum.md)
and creates a [`SocketAddr::V6`](../../net/socket-addr-enum/socket-addr-enum.md) for an [`IpAddr::V6`](../../net/ip-addr-enum/ip-addr-enum.md).

`u16` is treated as port of the newly created [`SocketAddr`](../../net/socket-addr-enum/socket-addr-enum.md).

## `From<[T; 1]>` for `(T,)`

```rust
impl<T> From<[T; N]> for (T₁, T₂, …, Tₙ)
```

Stable since 1.71.0.

This trait is implemented for tuples up to twelve items long.

## `From<(T,)>` for `[T; 1]`

```rust
impl<T> From<(T₁, T₂, …, Tₙ)> for [T; N]
```

Stable since 1.71.0.

This trait is implemented for tuples up to twelve items long.

Source: [`socket_addr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/net/socket_addr.rs#L664), [`tuple.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/tuple.rs).
