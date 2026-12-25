# Building auxiliary crates: `aux-build`, `aux-crate`, `aux-bin` and `aux-codegen-backend`

It is common that some tests require additional auxiliary crates to be compiled.
There are multiple [directives](test-directives/directive-syntax-and-listing.md) to assist with that:

- `aux-build`
- `aux-crate`
- `aux-bin`
- `aux-codegen-backend`
- `proc-macro`

`aux-build` will build a separate crate from the named source file.
The source file should be in a directory called `auxiliary` beside the test file.

```rust,ignore
//@ aux-build: my-helper.rs

extern crate my_helper;
// ... You can use my_helper.
```

The aux crate will be built as a dylib if possible (unless on a platform that
does not support them, or the `no-prefer-dynamic` header is specified in the aux file).
The `-L` flag is used to find the extern crates.

`aux-crate` is very similar to `aux-build`.
However, it uses the `--extern` flag
to link to the extern crate to make the crate be available as an extern prelude.
That allows you to specify the additional syntax of the `--extern` flag,
such as renaming a dependency.
For example, `//@ aux-crate: foo=bar.rs` will compile
`auxiliary/bar.rs` and make it available under the name `foo` within the test.
This is similar to how Cargo does dependency renaming.
It is also possible to specify [`--extern` modifiers](https://github.com/rust-lang/rust/issues/98405).
For example, `//@ aux-crate: noprelude:foo=bar.rs`.

`aux-bin` is similar to `aux-build` but will build a binary instead of a library.
The binary will be available in `auxiliary/bin` relative to the working directory of the test.

`aux-codegen-backend` is similar to `aux-build`,
but will then pass the compiled dylib to `-Zcodegen-backend` when building the main file.
This will only work for tests in `tests/ui-fulldeps`, since it requires the use of compiler crates.

Source: [`compiletest`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/tests/compiletest.md#building-auxiliary-crates).
