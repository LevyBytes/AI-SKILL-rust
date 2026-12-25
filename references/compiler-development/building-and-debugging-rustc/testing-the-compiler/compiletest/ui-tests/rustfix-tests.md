# Rustfix tests: `run-rustfix` and `.fixed` files

UI tests can validate that diagnostic suggestions apply correctly and that the
resulting changes compile correctly.
This can be done with the `run-rustfix` directive:

```rust,ignore
//@ run-rustfix
//@ check-pass
#![crate_type = "lib"]

pub struct not_camel_case {}
//~^ WARN `not_camel_case` should have an upper camel case name
//~| HELP convert the identifier to upper camel case
//~| SUGGESTION NotCamelCase
```

Rustfix tests should have a file with the `.fixed` extension which contains the
source file after the suggestion has been applied.

- When the test is run, compiletest first checks that the correct lint/warning is generated.
- Then, it applies the suggestion and compares against `.fixed` (they must match).
- Finally, the fixed source is compiled, and this compilation is required to succeed.

Usually when creating a rustfix test you will generate the `.fixed` file
automatically with the `x test --bless` option.

The `run-rustfix` directive will cause *all* suggestions to be applied, even if
they are not [`MachineApplicable`](../../../../supporting-infrastructure/errors-and-lints/suggestions.md).
If this is a problem, then you can add the `rustfix-only-machine-applicable` directive in
addition to `run-rustfix`.
This should be used if there is a mixture of
different suggestion levels, and some of the non-machine-applicable ones do not apply cleanly.

Source: [`ui`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/tests/ui.md#rustfix-tests).
