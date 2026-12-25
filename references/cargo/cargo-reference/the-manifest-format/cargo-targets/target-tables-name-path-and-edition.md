# Configuring a target: `[lib]` and `[[bin]]` tables with `name`, `path` and `edition`

All of the  `[lib]`, `[[bin]]`, `[[example]]`, `[[test]]`, and `[[bench]]`
sections in `Cargo.toml` support similar configuration for specifying how a
target should be built. The double-bracket sections like `[[bin]]` are
[array-of-table of TOML](https://toml.io/en/v1.0.0-rc.3#array-of-tables),
which means you can write more than one `[[bin]]` section to make several
executables in your crate. You can only specify one library, so `[lib]` is a
normal TOML table.

The following is an overview of the TOML settings for each target, with each
field described in detail below.

```toml
[lib]
name = "foo"           # The name of the target.
path = "src/lib.rs"    # The source file of the target.
test = true            # Is tested by default.
doctest = true         # Documentation examples are tested by default.
bench = true           # Is benchmarked by default.
doc = true             # Is documented by default.
proc-macro = false     # Set to `true` for a proc-macro library.
harness = true         # Use libtest harness.
crate-type = ["lib"]   # The crate types to generate.
required-features = [] # Features required to build this target (N/A for lib).
```

## The `name` field

The `name` field specifies the name of the target, which corresponds to the
filename of the artifact that will be generated. For a library, this is the
crate name that dependencies will use to reference it.

For the library target, this defaults to the name of the package , with any
dashes replaced with underscores. For the default binary (`src/main.rs`),
it also defaults to the name of the package, with no replacement for dashes.
For [auto discovered](target-auto-discovery.md) targets, it defaults to the
directory or file name.

This is required for all targets except `[lib]`.

## The `path` field

The `path` field specifies where the source for the crate is located, relative
to the `Cargo.toml` file.

If not specified, the [inferred path](target-auto-discovery.md) is used based on
the target name.

## The `edition` field

The `edition` field defines the [Rust edition](../../../../editions/about-the-edition-guide.md) the target will use. If not
specified, it defaults to the [`edition` field](../edition-field.md#the-edition-field) for the
`[package]`.

> [!IMPORTANT]
> This field is deprecated and will be removed in a future Edition

Source: [`cargo-targets`](https://doc.rust-lang.org/1.100.1/cargo/reference/cargo-targets.html#configuring-a-target).
