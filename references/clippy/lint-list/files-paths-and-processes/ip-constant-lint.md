# `clippy::ip_constant` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.89.0.

Message: hardcoded localhost IP address

## What it does

Checks for IP addresses that could be replaced with predefined constants such as
`Ipv4Addr::new(127, 0, 0, 1)` instead of using the appropriate constants.

## Why is this bad?

Using specific IP addresses like `127.0.0.1` or `::1` is less clear and less maintainable than using the
predefined constants `Ipv4Addr::LOCALHOST` or `Ipv6Addr::LOCALHOST`. These constants improve code
readability, make the intent explicit, and are less error-prone.

## Example

```rust,no_run
use std::net::{Ipv4Addr, Ipv6Addr};

// IPv4 loopback
let addr_v4 = Ipv4Addr::new(127, 0, 0, 1);

// IPv6 loopback
let addr_v6 = Ipv6Addr::new(0, 0, 0, 0, 0, 0, 0, 1);
```

Use instead:

```rust,no_run
use std::net::{Ipv4Addr, Ipv6Addr};

// IPv4 loopback
let addr_v4 = Ipv4Addr::LOCALHOST;

// IPv6 loopback
let addr_v6 = Ipv6Addr::LOCALHOST;
```

Source: [`methods/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/methods/mod.rs#L1188).
