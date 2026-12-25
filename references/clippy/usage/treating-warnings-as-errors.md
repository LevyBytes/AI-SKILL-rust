# Treating Clippy warnings as errors

## Elevating warning to errors

For [CI](../continuous-integration/denying-warnings-in-ci.md) all warnings can be elevated to errors which will in turn fail
the build and cause Clippy to exit with a code other than `0`.

Since Cargo 1.97, the recommended way to do this is by using the [`build.warnings`](../../cargo/cargo-reference/configuration/compiler-settings/build-warnings.md) config option.

It can be enabled on the command line using the environment variable:

```bash
CARGO_BUILD_WARNINGS=deny cargo clippy
```

.. or permanently, in `.cargo/config.toml`:

```toml
# .cargo/config.toml
[build]
warnings = "deny"
```

> _Note:_ Using `CARGO_BUILD_WARNINGS=deny` (or `-D warnings`) will cause your build to fail if **any** warnings
> are found in your code. That includes warnings found by rustc (e.g.
> `dead_code`, etc.)

If you use an older version of Cargo, you can use the following instead:

```bash
cargo clippy -- -Dwarnings
```

Note, however, that this will invalidate build caches and is therefore not recommended.

For more information on configuring lint levels, see the [rustc documentation](../../compiler/lints/places-that-set-a-lint-level.md).

Source: [`usage`](https://doc.rust-lang.org/1.100.1/clippy/usage.html#elevating-warning-to-errors).
