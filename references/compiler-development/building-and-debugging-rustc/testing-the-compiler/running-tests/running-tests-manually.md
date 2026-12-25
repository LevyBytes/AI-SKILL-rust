# Running tests manually with `rustc +stage1`

Sometimes it's easier and faster to just run the test by hand.
Most tests are just `.rs` files, so after [creating a rustup
toolchain](../../how-to-build-and-run-the-compiler/creating-a-rustup-toolchain.md), you
can do something like:

```text
rustc +stage1 tests/ui/issue-1234.rs
```

This is much faster, but doesn't always work.
For example, some tests include
directives that specify specific compiler flags, or which rely on other crates,
and they may not run the same without those options.

Source: [`running`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/tests/running.md#running-tests-manually).
