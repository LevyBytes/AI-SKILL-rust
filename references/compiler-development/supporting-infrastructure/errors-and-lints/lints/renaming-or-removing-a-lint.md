# Renaming or removing a lint

If it is determined that a lint is either improperly named or no longer needed,
the lint must be registered for renaming or removal, which will trigger a warning if a user tries
to use the old lint name.
To declare a rename/remove, add a line with
[`store.register_renamed`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint/struct.LintStore.html#method.register_renamed) or [`store.register_removed`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint/struct.LintStore.html#method.register_removed) to the code of the
[`rustc_lint::register_builtins`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint/fn.register_builtins.html) function.

```rust,ignore
store.register_renamed("single_use_lifetime", "single_use_lifetimes");
```

Source: [`diagnostics`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/diagnostics.md#renaming-or-removing-a-lint).
