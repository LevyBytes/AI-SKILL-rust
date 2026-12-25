# Rust 1.7.0 (2016-03-03): Misc and Cargo

## Misc

* [When running tests with `--test`, rustdoc will pass `--cfg`
  arguments to the compiler](https://github.com/rust-lang/rust/pull/30372).
* [The compiler is built with RPATH information by default](https://github.com/rust-lang/rust/pull/30353).
  This means that it will be possible to run `rustc` when installed in
  unusual configurations without configuring the dynamic linker search
  path explicitly.
* [`rustc` passes `--enable-new-dtags` to GNU ld](https://github.com/rust-lang/rust/pull/30394). This makes
  any RPATH entries (emitted with `-C rpath`) *not* take precedence
  over `LD_LIBRARY_PATH`.

## Cargo

* [`cargo rustc` accepts a `--profile` flag that runs `rustc` under
  any of the compilation profiles, 'dev', 'bench', or 'test'](https://github.com/rust-lang/cargo/pull/2224).
* [The `rerun-if-changed` build script directive no longer causes the
  build script to incorrectly run twice in certain scenarios](https://github.com/rust-lang/cargo/pull/2279).

Source: [`RELEASES.md`](https://github.com/rust-lang/rust/blob/1.100.1/RELEASES.md).
