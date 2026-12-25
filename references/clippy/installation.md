# Installing Clippy

## Installation

If you're using `rustup` to install and manage your Rust toolchains, Clippy is
usually **already installed**. In that case you can skip this chapter and go to
the [Usage](usage/running-cargo-clippy.md) chapter.

> Note: If you used the `minimal` profile when installing a Rust toolchain,
> Clippy is not automatically installed.

### Using Rustup

If Clippy was not installed for a toolchain, it can be installed with

```
$ rustup component add clippy [--toolchain=<name>]
```

### From Source

Take a look at the [Basics](development/basics/install-from-source.md#install-from-source) chapter in the Clippy developer guide to find step-by-step
instructions on how to build and install Clippy from source.

Source: [`installation`](https://doc.rust-lang.org/1.100.1/clippy/installation.html).
