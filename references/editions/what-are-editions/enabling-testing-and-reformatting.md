# Enabling the new edition, testing your code and reformatting with rustfmt

## Enabling the new edition to use new features

In order to use some new features, you must explicitly opt in to the new
edition. Once you're ready to continue, change your `Cargo.toml` to add the new
`edition` key/value pair. For example:

```toml
[package]
name = "foo"
version = "0.1.0"
edition = "2018"
```

If there's no `edition` key, Cargo will default to Rust 2015. But in this case,
we've chosen `2018`, and so our code will compile with Rust 2018!

## Testing your code in the new edition

The next step is to test your project on the new edition.
Run your project tests to verify that everything still works, such as running [`cargo test`](../../cargo/cargo-commands/build-commands/cargo-test/cargo-test-description.md).
If new warnings are issued, you may want to consider running `cargo fix` again (without the `--edition` flag) to apply any suggestions given by the compiler.

At this point, you may still need to do some manual changes. For example, the automatic migration does not update doctests, and build-time code generation or macros may need manual updating. See the [advanced migrations chapter](how-migrations-work-and-broken-code.md) for more information.

Congrats! Your code is now valid in both Rust 2015 and Rust 2018!

## Reformatting with rustfmt

If you use [rustfmt](https://github.com/rust-lang/rustfmt) to automatically maintain formatting within your project, then you should consider reformatting using the new formatting rules of the new edition.

Before reformatting, if you are using a source control tool such as `git`, you may want to commit all the changes you have made up to this point before taking this step. It can be useful to put formatting changes in a separate commit, because then you can see which changes are just formatting versus other code changes, and also possibly ignore the formatting changes in `git blame`.

```console
cargo fmt
```

See the [style editions chapter](../rust-2024/rustfmt/rustfmt-style-edition.md) for more information.

Source: [`transitioning-an-existing-project-to-a-new-edition`](https://doc.rust-lang.org/1.100.1/edition-guide/editions/transitioning-an-existing-project-to-a-new-edition.html#enabling-the-new-edition-to-use-new-features).
