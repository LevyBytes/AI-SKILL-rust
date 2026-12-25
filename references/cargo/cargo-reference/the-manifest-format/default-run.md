# The `default-run` field: which binary `cargo run` starts

The `default-run` field in the `[package]` section of the manifest can be used
to specify a default binary picked by [`cargo run`](../../cargo-commands/build-commands/cargo-run/cargo-run-description.md). For example, when there is
both `src/bin/a.rs` and `src/bin/b.rs`:

```toml
[package]
default-run = "a"
```

Source: [`manifest`](https://doc.rust-lang.org/1.100.1/cargo/reference/manifest.html#the-default-run-field).
