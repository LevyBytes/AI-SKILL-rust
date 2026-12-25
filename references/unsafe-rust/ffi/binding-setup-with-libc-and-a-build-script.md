# Foreign Function Interface: Introduction, `libc` and the build script

This guide will use the [snappy](https://github.com/google/snappy)
compression/decompression library as an introduction to writing bindings for
foreign code. Rust is currently unable to call directly into a C++ library, but
snappy includes a C interface (documented in
[`snappy-c.h`](https://github.com/google/snappy/blob/master/snappy-c.h)).

## A note about libc

Many of these examples use [the `libc` crate](https://crates.io/crates/libc), which provides various
type definitions for C types, among other things. If you’re trying out these
examples yourself, you’ll need to add `libc` to your `Cargo.toml`:

```toml
[dependencies]
libc = "0.2.0"
```

## Prepare the build script

Because [snappy](https://github.com/google/snappy) is a static library by default, so there is no stdc++ linked in the output artifact. 
In order to use this foreign library in Rust, we have to manually specify that we want to link stdc++ std to our project.
The easiest way to do this is by setting up a build script.

First edit `Cargo.toml`, inside `package` add `build = "build.rs"`:

```toml
[package]
...
build = "build.rs"
```

Then create a new file at the root of your workspace, named `build.rs`:

```rust
// build.rs
fn main() {
    println!("cargo:rustc-link-lib=dylib=stdc++"); // This line may be unnecessary for some environments.
    println!("cargo:rustc-link-search=<YOUR SNAPPY LIBRARY PATH>");
}
```

For more information, please read [The Cargo Book - build script](../../cargo/cargo-reference/build-scripts/overview-and-life-cycle.md).

Source: [`ffi`](https://doc.rust-lang.org/1.100.1/nomicon/ffi.html).
