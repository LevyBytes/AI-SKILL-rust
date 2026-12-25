# Default profiles: settings of `dev`, `debug`, `release`, `test` and `bench`

## dev

The `dev` profile is used for normal development. It is the
default for build commands like [`cargo build`](../../cargo-commands/build-commands/cargo-build/cargo-build-description.md), and is used for `cargo install --profile dev`.

The default settings for the `dev` profile are:

```toml
[profile.dev]
opt-level = 0
debug = true
split-debuginfo = '...'  # Platform-specific.
strip = "none"
debug-assertions = true
overflow-checks = true
lto = false
panic = 'unwind'
incremental = true
codegen-units = 256
rpath = false
```

## debug

The `debug` profile is used for creating binaries to run with a debugger. It is used with `cargo build --profile debug` and `cargo install --debug`.

The default settings for the `debug` profile are:

```toml
[profile.debug]
inherits = "dev"
```

## release

The `release` profile is intended for optimized artifacts used for releases
and in production. This profile is used when the `--release` flag is used, and
is the default for [`cargo install`](../../cargo-commands/package-commands/cargo-install-description.md).

The default settings for the `release` profile are:

```toml
[profile.release]
opt-level = 3
debug = false
split-debuginfo = '...'  # Platform-specific.
strip = "none"
debug-assertions = false
overflow-checks = false
lto = false
panic = 'unwind'
incremental = false
codegen-units = 16
rpath = false
```

## test

The `test` profile is the default profile used by [`cargo test`](../../cargo-commands/build-commands/cargo-test/cargo-test-description.md).

The default settings for the `test` profile are:

```toml
[profile.test]
inherits = "dev"
```

## bench

The `bench` profile is the default profile used by [`cargo bench`](../../cargo-commands/build-commands/cargo-bench/cargo-bench-description.md).

The default settings for the `bench` profile are:

```toml
[profile.bench]
inherits = "release"
```

Source: [`profiles`](https://doc.rust-lang.org/1.100.1/cargo/reference/profiles.html#dev).
