# Rust 1.14.0 (2016-12-22): Cargo and Tooling

## Cargo

* [Expose rustc cfg values to build scripts](https://github.com/rust-lang/cargo/pull/3243)
* [Allow cargo to work with read-only `CARGO_HOME`](https://github.com/rust-lang/cargo/pull/3259)
* [Fix passing --features when testing multiple packages](https://github.com/rust-lang/cargo/pull/3280)
* [Use a single profile set per workspace](https://github.com/rust-lang/cargo/pull/3249)
* [Load `replace` sections from lock files](https://github.com/rust-lang/cargo/pull/3220)
* [Ignore `panic` configuration for test/bench profiles](https://github.com/rust-lang/cargo/pull/3175)

## Tooling

* [rustup is the recommended Rust installation method](https://internals.rust-lang.org/t/beta-testing-rustup-rs/3316/204)
* This release includes host (rustc) builds for Linux on MIPS, PowerPC, and
  S390x. These are [tier 2](https://forge.rust-lang.org/platform-support.html) platforms and may have major defects. Follow the
  instructions on the website to install, or add the targets to an existing
  installation with `rustup target add`. The new target triples are:
  - `mips-unknown-linux-gnu`
  - `mipsel-unknown-linux-gnu`
  - `mips64-unknown-linux-gnuabi64`
  - `mips64el-unknown-linux-gnuabi64 `
  - `powerpc-unknown-linux-gnu`
  - `powerpc64-unknown-linux-gnu`
  - `powerpc64le-unknown-linux-gnu`
  - `s390x-unknown-linux-gnu `
* This release includes target (std) builds for ARM Linux running MUSL
  libc. These are [tier 2](https://forge.rust-lang.org/platform-support.html) platforms and may have major defects. Add the
  following triples to an existing rustup installation with `rustup target add`:
  - `arm-unknown-linux-musleabi`
  - `arm-unknown-linux-musleabihf`
  - `armv7-unknown-linux-musleabihf`
* This release includes [experimental support for WebAssembly](https://users.rust-lang.org/t/compiling-to-the-web-with-rust-and-emscripten/7627), via
  the `wasm32-unknown-emscripten` target. This target is known to have major
  defects. Please test, report, and fix.
* rustup no longer installs documentation by default. Run `rustup component add rust-docs` to install.
* [Fix line stepping in debugger](https://github.com/rust-lang/rust/pull/37310)
* [Enable line number debuginfo in releases](https://github.com/rust-lang/rust/pull/37280)

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
