# Reduce amount of generated debug information in the `dev` profile

Recommendation: Add to your `Cargo.toml` or `.cargo/config.toml`:

```toml
[profile.dev]
debug = "line-tables-only"

[profile.dev.package."*"]
debug = false

[profile.debugging]
inherits = "dev"
debug = true
```

This will:

- Change the [`dev` profile](../../cargo-reference/profiles/default-settings-of-built-in-profiles.md#dev) (default for development commands) to:
  - Limit [debug information](../../cargo-reference/profiles/debug-split-debuginfo-and-strip.md#debug) for workspace members to what is needed for useful panic backtraces
  - Avoid generating any debug information for dependencies
- Provide an opt-in for when debugging via [`--profile debugging`](../../cargo-reference/profiles/custom-profiles.md)

> **Note:** re-evaluating the `dev` profile is being tracked in [#15931](https://github.com/rust-lang/cargo/issues/15931).

Trade-offs:

- ✅ Faster code generation (`cargo build`)
- ✅ Faster link times
- ✅ Smaller disk usage of the `target` directory
- ❌ Requires a full rebuild to have a high-quality debugger experience

Source: [`build-performance`](https://doc.rust-lang.org/1.100.1/cargo/guide/build-performance.html#reduce-amount-of-generated-debug-information).
