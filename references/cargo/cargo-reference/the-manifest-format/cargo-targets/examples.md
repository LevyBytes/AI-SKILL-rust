# Examples: the `examples` directory

Files located under the [`examples` directory](../../../cargo-guide/package-layout.md) are example
uses of the functionality provided by the library. When compiled, they are
placed in the [`target/debug/examples` directory](../../build-cache.md).

Examples can use the public API of the package's library. They are also linked
with the [`[dependencies]`](../../specifying-dependencies/default-and-caret-version-requirements.md) and
[`[dev-dependencies]`](../../specifying-dependencies/development-dependencies.md) defined in `Cargo.toml`.

By default, examples are executable binaries (with a `main()` function). You
can specify the [`crate-type` field](crate-type-and-proc-macro.md#the-crate-type-field) to make an example
be compiled as a library:

```toml
[[example]]
name = "foo"
crate-type = ["staticlib"]
```

You can run individual executable examples with the [`cargo run`](../../../cargo-commands/build-commands/cargo-run/cargo-run-description.md) command with
the `--example <example-name>` option. Library examples can be built with
[`cargo build`](../../../cargo-commands/build-commands/cargo-build/cargo-build-description.md) with the `--example <example-name>` option. [`cargo install`](../../../cargo-commands/package-commands/cargo-install-description.md)
with the `--example <example-name>` option can be used to copy executable
binaries to a common location. Examples are compiled by [`cargo test`](../../../cargo-commands/build-commands/cargo-test/cargo-test-description.md) by
default to protect them from bit-rotting. Set [the `test`
field](test-doctest-bench-doc-and-harness.md#the-test-field) to `true` if you have `#[test]` functions in the
example that you want to run with [`cargo test`](../../../cargo-commands/build-commands/cargo-test/cargo-test-description.md).

Source: [`cargo-targets`](https://doc.rust-lang.org/1.100.1/cargo/reference/cargo-targets.html#examples).
