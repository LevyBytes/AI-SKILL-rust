# Custom `cfg` values: `cargo::rustc-cfg` and `cargo::rustc-check-cfg`

## `cargo::rustc-cfg=KEY[="VALUE"]`

The `rustc-cfg` instruction tells Cargo to pass the given value to the
[`--cfg` flag](../../../../compiler/command-line-arguments/cfg-and-check-cfg.md) to the compiler. This may be used for compile-time
detection of features to enable [conditional compilation](../../../../language/conditional-compilation/configuration-predicates.md). Custom cfgs
must either be expected using the `cargo::rustc-check-cfg`
instruction or usage will need to allow the [`unexpected_cfgs`](../../../../compiler/lint-list/attributes-and-macros/unexpected-cfgs-lint.md)
lint to avoid unexpected cfgs warnings.

Note that this does *not* affect Cargo's dependency resolution. This cannot be
used to enable an optional dependency, or enable other Cargo features.

Be aware that [Cargo features](../../features/defining-features.md) use the form `feature="foo"`. `cfg` values
passed with this flag are not restricted to that form, and may provide just a
single identifier, or any arbitrary key/value pair. For example, emitting
`cargo::rustc-cfg=abc` will then allow code to use `#[cfg(abc)]` (note the lack
of `feature=`). Or an arbitrary key/value pair may be used with an `=` symbol
like `cargo::rustc-cfg=my_component="foo"`. The key should be a Rust
identifier, the value should be a string.

## `cargo::rustc-check-cfg=CHECK_CFG`

Add to the list of expected config names and values that is used when checking
the _reachable_ cfg expressions with the [`unexpected_cfgs`](../../../../compiler/lint-list/attributes-and-macros/unexpected-cfgs-lint.md) lint.

The syntax of `CHECK_CFG` mirrors the `rustc` [`--check-cfg` flag](../../../../compiler/command-line-arguments/cfg-and-check-cfg.md), see
[Checking conditional configurations](../../../../compiler/checking-conditional-configurations/specifying-expected-names-and-values.md) for more details.

The instruction can be used like this:

```rust,no_run
// build.rs
println!("cargo::rustc-check-cfg=cfg(foo, values(\"bar\"))");
if foo_bar_condition {
    println!("cargo::rustc-cfg=foo=\"bar\"");
}
```

Note that all possible cfgs should be defined, regardless of which cfgs are
currently enabled. This includes all possible values of a given cfg name.

It is recommended to group the `cargo::rustc-check-cfg` and
[`cargo::rustc-cfg`](../../../../compiler/command-line-arguments/cfg-and-check-cfg.md) instructions as closely as possible in order to
avoid typos, missing check-cfg, stale cfgs...

See also the
[conditional compilation](../examples/conditional-compilation.md) example.

> **MSRV:** Respected as of 1.80

Source: [`build-scripts`](https://doc.rust-lang.org/1.100.1/cargo/reference/build-scripts.html#rustc-cfg).
