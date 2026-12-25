# `clippy::repr_packed_without_abi` (suspicious)

Group: `clippy::suspicious`. Default level: warn. Added in: 1.85.0.

Message: ensures that `repr(packed)` always comes with a qualified ABI

## What it does

Checks for items with `#[repr(packed)]`-attribute without ABI qualification

## Why is this bad?

Without qualification, `repr(packed)` implies `repr(Rust)`. The Rust-ABI is inherently unstable.
While this is fine as long as the type is accessed correctly within Rust-code, most uses
of `#[repr(packed)]` involve FFI and/or data structures specified by network-protocols or
other external specifications. In such situations, the unstable Rust-ABI implied in
`#[repr(packed)]` may lead to future bugs should the Rust-ABI change.

In case you are relying on a well defined and stable memory layout, qualify the type's
representation using the `C`-ABI. Otherwise, if the type in question is only ever
accessed from Rust-code according to Rust's rules, use the `Rust`-ABI explicitly.

## Example

```rust,no_run
#[repr(packed)]
struct NetworkPacketHeader {
    header_length: u8,
    header_version: u16
}
```

Use instead:

```rust,no_run
#[repr(C, packed)]
struct NetworkPacketHeader {
    header_length: u8,
    header_version: u16
}
```

Source: [`attrs/mod.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/attrs/mod.rs#L331).
