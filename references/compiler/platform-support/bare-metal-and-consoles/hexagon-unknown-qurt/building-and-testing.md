# `hexagon-unknown-qurt`: building and testing

## Building the target

You can build Rust with support for the target by adding it to the `target`
list in `bootstrap.toml`:

```toml
[build]
build-stage = 1
host = ["<target for your host>"]
target = ["<target for your host>", "hexagon-unknown-qurt"]

[target.hexagon-unknown-qurt]
cc = "hexagon-clang"
cxx = "hexagon-clang++"
ranlib = "llvm-ranlib"
ar = "llvm-ar"
llvm-libunwind = 'in-tree'
```

Replace `<target for your host>` with `x86_64-unknown-linux-gnu` or whatever
else is appropriate for your host machine.

## Building Rust programs

[No pre-compiled artifacts: build Rust with the target enabled, or `core` with `build-std`](../../apple/x86-64h-apple-darwin.md#building-rust-programs).

## Testing

Since `hexagon-unknown-qurt` requires the QuRT runtime environment, testing requires
either:

- Hexagon hardware with QuRT
- `hexagon-sim`
- QEMU (`qemu-system-hexagon`)

Source: [`hexagon-unknown-qurt`](https://doc.rust-lang.org/1.100.1/rustc/platform-support/hexagon-unknown-qurt.html#building-the-target).
