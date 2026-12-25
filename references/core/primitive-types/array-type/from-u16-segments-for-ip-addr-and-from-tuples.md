# `array`: `From<[u16; 8]>` for `IpAddr`, and `From` between arrays and tuples

## `From<[u16; 8]>` for `IpAddr`

```rust
impl From<[u16; 8]> for IpAddr {
    fn from(segments: [u16; 8]) -> IpAddr;
}
```

Stable since 1.17.0; const is nightly-only: `const_convert`.

Creates an `IpAddr::V6` from an eight element 16-bit array.

### Examples

```rust
use std::net::{IpAddr, Ipv6Addr};

let addr = IpAddr::from([
    0x20du16, 0x20cu16, 0x20bu16, 0x20au16,
    0x209u16, 0x208u16, 0x207u16, 0x206u16,
]);
assert_eq!(
    IpAddr::V6(Ipv6Addr::new(
        0x20d, 0x20c, 0x20b, 0x20a,
        0x209, 0x208, 0x207, 0x206,
    )),
    addr
);
```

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

Source: [`ip_addr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/net/ip_addr.rs#L2415), [`tuple.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/tuple.rs).
