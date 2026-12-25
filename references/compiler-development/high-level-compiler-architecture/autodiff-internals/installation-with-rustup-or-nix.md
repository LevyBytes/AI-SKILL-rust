# Installation of `std::autodiff` with rustup or Nix

Most users can enable `std::autodiff` on their latest nightly toolchain by installing the `enzyme` component with rustup, if they are using one of these platforms:

- **Linux**: with `x86_64-unknown-linux-gnu` or `aarch64-unknown-linux-gnu`
- **macOS**: with `aarch64-apple-darwin` or `x86_64-apple-darwin`
- **Windows**: with `x86_64-llvm-mingw` or `aarch64-llvm-mingw`

As a rustc/enzyme/autodiff contributor, or if you need any other platform, you can build rustc including autodiff from source.
Please open an issue if you want help enabling automatic builds for your preferred target.

## Installation guide

If you want to use `std::autodiff` on Linux, macOS, or Windows and don't plan to contribute PR's to the project, then we recommend to just use your existing nightly installation and download the missing component.
Please run:

```console
rustup +nightly component add enzyme
```

Older rustup versions are not aware of this component, so if you run into issues try updating rustup itself:

```console
rustup self update
rustup +nightly component add enzyme
```

## Installation guide for Nix

On [Nix](https://nixos.org/), you can declare a nightly Rust toolchain with the Enzyme component using the [oxalica rust-overlay](https://github.com/oxalica/rust-overlay).

For example:

```nix
rust-bin.selectLatestNightlyWith (toolchain: toolchain.default.override {
  extensions = [ "enzyme" ];
})
```

Alternatively, you can create a [toolchain file](https://rust-lang.github.io/rustup/overrides.html#the-toolchain-file) that declares the Enzyme component such as

```toml
[toolchain]
channel = "nightly-2026-06-23"
components = [ "enzyme" ]
```

and consume it in the overlay

```nix
rust-bin.fromRustupToolchainFile ./rust-toolchain.toml
```

Source: [`installation`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/autodiff/installation.md).
