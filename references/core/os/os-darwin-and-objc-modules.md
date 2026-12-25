# `core::os`, `core::os::darwin` and `core::os::darwin::objc` modules

## `core::os` module

Module `core::os`. Nightly-only: `darwin_objc`.

OS-specific functionality.

## `core::os::darwin` module

Module `core::os::darwin`. Nightly-only: `darwin_objc`. Available with `cfg(target_vendor = "apple")`.

Platform-specific extensions to `core` for Darwin / Apple platforms.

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

## `core::os::darwin::objc` module

Module `core::os::darwin::objc`. Nightly-only: `darwin_objc`.

Defines types and macros for Objective-C interoperability.

Source: [`os`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/os/mod.rs), [`darwin`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/os/darwin/mod.rs), [`objc.rs`](https://github.com/rust-lang/rust/blob/1.100.1/library/core/src/os/darwin/objc.rs).
