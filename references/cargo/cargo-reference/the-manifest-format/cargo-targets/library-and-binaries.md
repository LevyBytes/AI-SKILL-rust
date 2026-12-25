# Cargo targets: library and binaries

## Cargo Targets

Cargo packages consist of *targets* which correspond to source files which can
be compiled into a crate. Packages can have [library](#library),
[binary](#binaries), [example](examples.md), [test](tests.md), and
[benchmark](benchmarks.md) targets. The list of targets can be configured in the
`Cargo.toml` manifest, often [inferred automatically](target-auto-discovery.md)
by the [directory layout](../../../cargo-guide/package-layout.md) of the source files.

See [Configuring a target](target-tables-name-path-and-edition.md) below for details on
configuring the settings for a target.

## Library

The library target defines a "library" that can be used and linked by other
libraries and executables. The filename defaults to `src/lib.rs`, and the name
of the library defaults to the name of the package, with any dashes replaced
with underscores. A package can have only one library. The settings for the
library can be [customized](target-tables-name-path-and-edition.md) in the `[lib]` table in `Cargo.toml`.

```toml
# Example of customizing the library in Cargo.toml.
[lib]
crate-type = ["cdylib"]
bench = false
```

## Binaries

Binary targets are executable programs that can be run after being compiled.
A binary's source can be `src/main.rs` and/or stored in the [`src/bin/`
directory](../../../cargo-guide/package-layout.md). For `src/main.rs`, the default binary name is the
package name. The settings for each binary can be [customized](target-tables-name-path-and-edition.md) in the`[[bin]]`
tables in `Cargo.toml`.

Binaries can use the public API of the package's library. They are also linked
with the [`[dependencies]`](../../specifying-dependencies/default-and-caret-version-requirements.md) defined in `Cargo.toml`.

You can run individual binaries with the [`cargo run`](../../../cargo-commands/build-commands/cargo-run/cargo-run-description.md) command with the `--bin <bin-name>` option. [`cargo install`](../../../cargo-commands/package-commands/cargo-install-description.md) can be used to copy the executable to a
common location.

```toml
# Example of customizing binaries in Cargo.toml.
[[bin]]
name = "cool-tool"
test = false
bench = false

[[bin]]
name = "frobnicator"
required-features = ["frobnicate"]
```

Source: [`cargo-targets`](https://doc.rust-lang.org/1.100.1/cargo/reference/cargo-targets.html).
