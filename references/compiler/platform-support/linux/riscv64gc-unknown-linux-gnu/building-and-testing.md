# `riscv64gc-unknown-linux-gnu`: building the target, building Rust programs and testing

## Building the target

This target is distributed through `rustup`, and otherwise requires no
special configuration.

If you need to build your own Rust for some reason though, the target can be
enabled in `bootstrap.toml`. For example:

```toml
[build]
target = ["riscv64gc-unknown-linux-gnu"]
```

## Building Rust programs

On a riscv64gc-unknown-linux-gnu host, the `riscv64gc-unknown-linux-gnu`
target should be automatically installed and used by default.

On all other hosts, add the target:

```bash
rustup target add riscv64gc-unknown-linux-gnu
```

Then cross compile crates with:

```bash
cargo build --target riscv64gc-unknown-linux-gnu
```

## Testing

[Testing and running the target, and cross builds on the host](../s390x-unknown-linux-musl.md#testing).

Source: [`riscv64gc-unknown-linux-gnu`](https://doc.rust-lang.org/1.100.1/rustc/platform-support/riscv64gc-unknown-linux-gnu.html#building-the-target).
