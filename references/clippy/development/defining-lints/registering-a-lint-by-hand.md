# Registering a lint by hand: `cargo dev update_lints` and `late_lint_methods!`

## Lint registration

If we run the `cargo dev new_lint` command for a new lint, the lint will be
automatically registered and there is nothing more to do.

However, sometimes we might want to declare a new lint by hand. In this case,
we'd use `cargo dev update_lints` command afterwards.

When a lint is manually declared, we might need to register the lint pass
manually by adding an entry to the `late_lint_methods!` macro invocation in
`clippy_lints/src/lib.rs`, at the `// add late passes here` marker:

```rust
FooFunctions: foo_functions::FooFunctions = foo_functions::FooFunctions,
```

As you might have guessed, where there's something late, there is something
early: in Clippy there is an `early_lint_methods!` macro as well. More on early
vs. late passes in the [Lint Passes](../choosing-a-pass-and-early-lint-pass.md) chapter.

Without an entry in one of `early_lint_methods!` or `late_lint_methods!`, the
lint pass in question will not be run.

Source: [`defining_lints`](https://doc.rust-lang.org/1.100.1/clippy/development/defining_lints.html#lint-registration).
