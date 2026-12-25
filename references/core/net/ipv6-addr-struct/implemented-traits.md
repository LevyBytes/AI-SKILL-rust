# Traits implemented by `Ipv6Addr`

## Operator traits

```rust
impl Not for Ipv6Addr
impl Not for &Ipv6Addr
impl BitAndAssign for Ipv6Addr
impl BitAndAssign<&Ipv6Addr> for Ipv6Addr
impl BitAnd for Ipv6Addr
impl BitAnd<&Ipv6Addr> for Ipv6Addr
impl BitAnd<Ipv6Addr> for &Ipv6Addr
impl BitAnd<&Ipv6Addr> for &Ipv6Addr
impl BitOrAssign for Ipv6Addr
impl BitOrAssign<&Ipv6Addr> for Ipv6Addr
impl BitOr for Ipv6Addr
impl BitOr<&Ipv6Addr> for Ipv6Addr
impl BitOr<Ipv6Addr> for &Ipv6Addr
impl BitOr<&Ipv6Addr> for &Ipv6Addr
```

## Conversion traits

```rust
impl From<Ipv6Addr> for IpAddr
impl From<Ipv6Addr> for u128
impl From<u128> for Ipv6Addr
impl From<[u8; 16]> for Ipv6Addr
impl From<[u16; 8]> for Ipv6Addr
impl FromStr for Ipv6Addr
```

## Comparison, cloning, hashing and marker traits

```rust
impl Clone for Ipv6Addr
impl StructuralPartialEq for Ipv6Addr
impl PartialEq for Ipv6Addr
impl Eq for Ipv6Addr
impl Copy for Ipv6Addr
impl Hash for Ipv6Addr
impl PartialEq<IpAddr> for Ipv6Addr
impl PartialEq<Ipv6Addr> for IpAddr
impl PartialOrd for Ipv6Addr
impl PartialOrd<Ipv6Addr> for IpAddr
impl PartialOrd<IpAddr> for Ipv6Addr
impl Ord for Ipv6Addr
```

## Formatting and error traits

```rust
impl Display for Ipv6Addr
impl Debug for Ipv6Addr
```

## Iterator traits

```rust
impl TrustedStep for Ipv6Addr
impl Step for Ipv6Addr
```

Source: [`ip_addr.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/net/ip_addr.rs#L168).
