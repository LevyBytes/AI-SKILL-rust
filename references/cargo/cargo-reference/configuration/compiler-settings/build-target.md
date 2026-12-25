# `build.target`: the default platform to compile for

* Type: string or array of strings
* Default: host platform
* Environment: `CARGO_BUILD_TARGET`

The default [target platform tuples](../../../appendix-glossary/target-and-test-targets.md#target) to compile to.

Possible values:

- [Values of `--target`: a supported target, `"host-tuple"` or a custom specification](../../../cargo-commands/build-commands/cargo-clean-command.md#clean-options).

Can be overridden with the `--target` CLI option.

```toml
[build]
target = ["x86_64-unknown-linux-gnu", "i686-unknown-linux-gnu"]
```

Source: [`config`](https://doc.rust-lang.org/1.100.1/cargo/reference/config.html#buildtarget).
