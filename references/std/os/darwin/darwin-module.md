# `std::os::darwin` module

Module `std::os::darwin`. Stable since 1.84.0. Available with `cfg(target_vendor = "apple")`.

Platform-specific extensions to `std` for Darwin / Apple platforms.

This is available on the following operating systems:

- macOS
- iOS
- tvOS
- watchOS
- visionOS

Note: This module is called "Darwin" as that's the name of the underlying
core OS of the above operating systems, but it should not be confused with
the `-darwin` suffix in the `x86_64-apple-darwin` and
`aarch64-apple-darwin` target names, which are mostly named that way for
legacy reasons.

Source: [`darwin`](https://github.com/rust-lang/rust/blob/1.100.1/library/std/src/os/darwin/mod.rs).
