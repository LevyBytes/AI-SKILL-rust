# Passing flags to commands invoked by `bootstrap`, and its environment variables

## Passing flags to commands invoked by `bootstrap`

Conveniently `./x` allows you to pass stage-specific flags to `rustc` and
`cargo` when bootstrapping.
The `RUSTFLAGS_BOOTSTRAP` environment variable is
passed as `RUSTFLAGS` to the bootstrap stage (`stage0`),
and `RUSTFLAGS_NOT_BOOTSTRAP` is passed when building artifacts for later stages.
`RUSTFLAGS` will work, but also affects the build of `bootstrap` itself,
so it will be rare to want to use it.
Finally, `MAGIC_EXTRA_RUSTFLAGS` bypasses the
`cargo` cache to pass flags to rustc without recompiling all dependencies.

- `RUSTDOCFLAGS`, `RUSTDOCFLAGS_BOOTSTRAP` and `RUSTDOCFLAGS_NOT_BOOTSTRAP` are
  analogous to `RUSTFLAGS`, but for `rustdoc`.
- `CARGOFLAGS` will pass arguments to cargo itself.
  `CARGOFLAGS_BOOTSTRAP` and `CARGOFLAGS_NOT_BOOTSTRAP` work analogously to `RUSTFLAGS_BOOTSTRAP`.
- `--test-args` will pass arguments through to the test runner.
  For `tests/ui`,
  this is `compiletest`.
  For unit tests and doc tests, this is the `libtest` runner.

Most test runners accept `--help`,
which you can use to find out the options accepted by the runner.

## Environment Variables

During bootstrapping, there are a bunch of compiler-internal environment variables that are used.
If you are trying to run an intermediate version of `rustc`,
sometimes you may need to set some of these environment variables manually.
Otherwise, you get an error like the following:

```text
thread 'main' panicked at 'RUSTC_STAGE was not set: NotPresent', library/core/src/result.rs:1165:5
```

If `./stageN/bin/rustc` gives an error about environment variables,
that usually means something is quite wrong -- such as you're trying to compile `rustc` or
`std` or something which depends on environment variables.
In the unlikely case that you actually need to invoke `rustc` in such a situation,
you can tell the bootstrap shim to print all `env` variables by adding `-vvv` to your `x` command.

Finally, bootstrap makes use of the [cc-rs crate](https://github.com/rust-lang/cc-rs) which has [its own
method](https://docs.rs/cc/latest/cc/#external-configuration-via-environment-variables) of configuring `C` compilers and `C` flags via environment variables.

Source: [`what-bootstrapping-does`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/building/bootstrapping/what-bootstrapping-does.md#passing-flags-to-commands-invoked-by-bootstrap).
