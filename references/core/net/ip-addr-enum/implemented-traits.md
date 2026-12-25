# Traits implemented by `IpAddr`

## Conversion traits

```rust
impl From<Ipv4Addr> for IpAddr
impl From<Ipv6Addr> for IpAddr
impl From<[u8; 4]> for IpAddr
impl From<[u8; 16]> for IpAddr
impl From<[u16; 8]> for IpAddr
impl FromStr for IpAddr
```

## Comparison, cloning, hashing and marker traits

```rust
impl Copy for IpAddr
impl Clone for IpAddr
impl Eq for IpAddr
impl StructuralPartialEq for IpAddr
impl PartialEq for IpAddr
impl Hash for IpAddr
impl PartialOrd for IpAddr
impl Ord for IpAddr
impl PartialEq<Ipv4Addr> for IpAddr
impl PartialEq<IpAddr> for Ipv4Addr
impl PartialOrd<Ipv4Addr> for IpAddr
impl PartialOrd<IpAddr> for Ipv4Addr
impl PartialEq<IpAddr> for Ipv6Addr
impl PartialEq<Ipv6Addr> for IpAddr
impl PartialOrd<Ipv6Addr> for IpAddr
impl PartialOrd<IpAddr> for Ipv6Addr
```

## Formatting and error traits

```rust
impl Display for IpAddr
impl Debug for IpAddr
```

Source: [`ip_addr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/net/ip_addr.rs#L30).
