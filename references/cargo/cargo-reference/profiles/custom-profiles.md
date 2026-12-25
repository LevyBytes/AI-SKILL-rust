# Custom profiles with `inherits`

In addition to the built-in profiles, additional custom profiles can be
defined. These may be useful for setting up multiple workflows and build
modes. When defining a custom profile, you must specify the `inherits` key to
specify which profile the custom profile inherits settings from when the
setting is not specified.

For example, let's say you want to compare a normal release build with a
release build with [LTO](opt-level-lto-and-codegen-units.md#lto) optimizations, you can specify something like
the following in `Cargo.toml`:

```toml
[profile.release-lto]
inherits = "release"
lto = true
```

The `--profile` flag can then be used to choose this custom profile:

```console
cargo build --profile release-lto
```

The output for each profile will be placed in a directory of the same name
as the profile in the [`target` directory](../build-cache.md). As in the example above, the
output would go into the `target/release-lto` directory.

Source: [`profiles`](https://doc.rust-lang.org/1.100.1/cargo/reference/profiles.html#custom-profiles).
