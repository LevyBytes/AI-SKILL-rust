# `Ipv6Addr`: `segments` and `from_segments`

## `segments`

```rust
#[must_use]
pub const fn segments(&self) -> [u16; 8]
```

`impl Ipv6Addr`. Stable since 1.0.0; const since 1.50.0.

Returns the eight 16-bit segments that make up this address.

### Examples

```rust
use std::net::Ipv6Addr;

assert_eq!(Ipv6Addr::new(0, 0, 0, 0, 0, 0xffff, 0xc00a, 0x2ff).segments(),
           [0, 0, 0, 0, 0, 0xffff, 0xc00a, 0x2ff]);
```

## `from_segments`

```rust
#[must_use]
pub const fn from_segments(segments: [u16; 8]) -> Ipv6Addr
```

`impl Ipv6Addr`. Stable since 1.91.0; const since 1.91.0.

Creates an `Ipv6Addr` from an eight element 16-bit array.

### Examples

```rust
use std::net::Ipv6Addr;

let addr = Ipv6Addr::from_segments([
    0x20du16, 0x20cu16, 0x20bu16, 0x20au16,
    0x209u16, 0x208u16, 0x207u16, 0x206u16,
]);
assert_eq!(
    Ipv6Addr::new(
        0x20d, 0x20c, 0x20b, 0x20a,
        0x209, 0x208, 0x207, 0x206,
    ),
    addr
);
```

Source: [`ip_addr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/net/ip_addr.rs#L1525).
