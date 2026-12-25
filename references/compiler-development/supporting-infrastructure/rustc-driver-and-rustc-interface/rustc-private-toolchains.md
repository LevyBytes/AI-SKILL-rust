# External `rustc_driver`s: `rustc_private` with official and custom toolchains

## Overview

The `rustc_private` feature allows external crates to use compiler internals.

## Using `rustc_private` with official toolchains

When using the `rustc_private` feature with official Rust toolchains distributed via rustup, you need to install two additional components:

1. **`rustc-dev`**: Provides compiler libraries
2. **`llvm-tools`**: Provides LLVM libraries required for linking

### Installation steps

Install both components using rustup:

```text
rustup component add rustc-dev llvm-tools
```

### Common error

Without the `llvm-tools` component, you'll encounter linking errors like:

```text
error: linking with `cc` failed: exit status: 1
  |
  = note: rust-lld: error: unable to find library -lLLVM-{version}
```

## Using `rustc-private` with Custom Toolchains

For custom-built toolchains or environments not using rustup, additional configuration is typically required:

### Requirements

- LLVM libraries must be available in your system's library search paths
- The LLVM version must match the one used to build your Rust toolchain

### Troubleshooting steps

1. Verify LLVM is installed and accessible
2. Ensure that library paths are set:
   ```sh
   export LD_LIBRARY_PATH=/path/to/llvm/lib:$LD_LIBRARY_PATH
   ```
3. Ensure your LLVM version is compatible with your Rust toolchain

## Additional resources

- [GitHub Issue #137421](https://github.com/rust-lang/rust/issues/137421) explains that `rustc_private` linker failures often occur because `llvm-tools` is not installed

Source: [`external-rustc-drivers`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/rustc-driver/external-rustc-drivers.md).
