# Narrowing (bisecting) regressions and downloading artifacts from CI

The [cargo-bisect-rustc](https://github.com/rust-lang/cargo-bisect-rustc) tool can be used as a quick and easy way to
find exactly which PR caused a change in `rustc` behavior.
It automatically downloads `rustc` PR artifacts and tests them against a project you provide
until it finds the regression.
You can then look at the PR to get more context on *why* it was changed.
 See [this tutorial](https://rust-lang.github.io/cargo-bisect-rustc/tutorial.html) on how to use it.

## Downloading artifacts from Rust's CI

The [rustup-toolchain-install-master](https://github.com/kennytm/rustup-toolchain-install-master) tool by kennytm can be used to
download the artifacts produced by Rust's CI for a specific SHA1 -- this
basically corresponds to the successful landing of some PR -- and then sets
them up for your local use.
This also works for artifacts produced by `@bors try`.
This is helpful when you want to examine the resulting build of a PR
without doing the build yourself.

Source: [`compiler-debugging`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/compiler-debugging.md#narrowing-bisecting-regressions).
