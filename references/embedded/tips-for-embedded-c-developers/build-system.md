# Build System: `build.rs` and cross-compiling

Most Rust crates are built using Cargo (although it is not required). This
takes care of many difficult problems with traditional build systems. However,
you may wish to customise the build process. Cargo provides [`build.rs`
scripts](../../cargo/cargo-reference/build-scripts/overview-and-life-cycle.md) for this purpose. They are Rust scripts which can interact with the
Cargo build system as required.

Common use cases for build scripts include:

* provide build-time information, for example statically embedding the build
  date or Git commit hash into your executable
* generate linker scripts at build time depending on selected features or other
  logic
* change the Cargo build configuration
* add extra static libraries to link against

At present there is no support for post-build scripts, which you might
traditionally have used for tasks like automatic generation of binaries from
the build objects or printing build information.

## Cross-Compiling

Using Cargo for your build system also simplifies cross-compiling. In most
cases it suffices to tell Cargo `--target thumbv6m-none-eabi` and find a
suitable executable in `target/thumbv6m-none-eabi/debug/myapp`.

For platforms not natively supported by Rust, you will need to build `libcore`
for that target yourself. On such platforms, [Xargo](https://github.com/japaric/xargo) can be used as a stand-in
for Cargo which automatically builds `libcore` for you.

Source: [`c-tips`](https://doc.rust-lang.org/1.100.1/embedded-book/c-tips/index.html#build-system). CC BY-SA 4.0, split and reformatted.
