# Codegen-units tests and `MONO_ITEM` comments

The tests in [`tests/codegen-units`](https://github.com/rust-lang/rust/tree/HEAD/tests/codegen-units) test the
[monomorphization](../../../mir-to-binaries/monomorphization.md) collector and CGU partitioning.

These tests work by running `rustc` with a flag to print the result of the
monomorphization collection pass, i.e., `-Zprint-mono-items`, and then special
annotations in the file are used to compare against that.

Then, the test should be annotated with comments of the form `//~ MONO_ITEM name` where `name` is the monomorphized string printed by rustc like `fn <u32 as Trait>::foo`.

To check for CGU partitioning, a comment of the form `//~ MONO_ITEM name @@ cgu`
where `cgu` is a space separated list of the CGU names and the linkage information in brackets.
For example: `//~ MONO_ITEM static function::FOO @@ statics[Internal]`

Source: [`compiletest`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/tests/compiletest.md#codegen-units-tests).
