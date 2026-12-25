# `arm64e-apple-darwin`

**Tier: 3 (with Host Tools)**

ARM64e macOS (11.0+, Big Sur+)

## Target maintainers

[@arttet](https://github.com/arttet)

## Requirements

Target for `macOS` on late-generation `M` series Apple chips.

See the docs on [`*-apple-darwin`](apple-darwin.md) for general macOS requirements.

## Building the target

You can build Rust with support for the targets by adding it to the `target` list in `bootstrap.toml`:

```toml
[build]
target = ["arm64e-apple-darwin"]
```

## Building Rust programs

[No pre-compiled artifacts: build Rust with the target enabled](arm64e-apple-ios.md#building-rust-programs); [Building the target](#building-the-target).

## Testing

The target does support running binaries on macOS platforms with `arm64e` architecture.

## Cross-compilation toolchains and C code

The targets do support `C` code.
To build compatible `C` code, you have to use XCode with the same compiler and flags.

Source: [`arm64e-apple-darwin`](https://doc.rust-lang.org/1.100.1/rustc/platform-support/arm64e-apple-darwin.html).
