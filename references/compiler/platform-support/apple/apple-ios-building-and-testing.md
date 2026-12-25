# `*-apple-ios`: building the target, building Rust programs and testing

## Building the target

The tier 2 targets are distributed through `rustup`, and can be installed
using one of:

```console
$ rustup target add aarch64-apple-ios
$ rustup target add aarch64-apple-ios-sim
$ rustup target add x86_64-apple-ios
```

The tier 3 targets can be built by enabling them for a `rustc` build in
`bootstrap.toml`, by adding, for example:

```toml
[build]
target = ["armv7s-apple-ios", "i386-apple-ios"]
```

Using the unstable `-Zbuild-std` with a nightly Cargo may also work.

## Building Rust programs

Rust programs can be built for these targets by specifying `--target`, if
`rustc` has been built with support for them. For example:

```console
$ rustc --target aarch64-apple-ios your-code.rs
```

Or if using Cargo and `-Zbuild-std`:

```console
$ cargo +nightly build -Zbuild-std --target armv7s-apple-ios
```

The simulator variants can be differentiated from the variants running
on-device with the `target_env = "sim"` cfg (or `target_abi = "sim"` before
Rust 1.91.0).

```rust
if cfg!(all(target_vendor = "apple", target_env = "sim")) {
    // Do something on the iOS/tvOS/visionOS/watchOS Simulator.
} else {
    // Everything else, like Windows and non-Simulator iOS.
}
```

This is similar to the `TARGET_OS_SIMULATOR` define in C code.

## Testing

Running and testing your code naturally requires either an actual device
running iOS, or the equivalent Xcode simulator environment. There exists
several tools in the ecosystem for running a Cargo project on one of these.
One of these tools is [`cargo-dinghy`](https://github.com/sonos/dinghy). [madsmtm/objc2#459](https://github.com/madsmtm/objc2/issues/459) contains a more
exhaustive list.

See also [testing on emulators in the `rustc-dev-guide`](../../../compiler-development/building-and-debugging-rustc/testing-the-compiler/running-tests/testing-on-emulators.md) for
instructions on running the standard library's test suite.

Source: [`apple-ios`](https://doc.rust-lang.org/1.100.1/rustc/platform-support/apple-ios.html#building-the-target).
