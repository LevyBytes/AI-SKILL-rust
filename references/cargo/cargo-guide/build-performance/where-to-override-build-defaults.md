# Optimizing build performance: Cargo and compiler configuration and where to put it

## Optimizing Build Performance

Cargo configuration options and source code organization patterns can help improve build performance, by prioritizing it over other aspects which may not be as important for your circumstances.

Same as when optimizing runtime performance, be sure to measure these changes against the workflows you actually care about, as we provide general guidelines and your circumstances may be different, it is possible that some of these approaches might actually make build performance worse for your use-case.

Example workflows to consider include:

- Compiler feedback as you develop (`cargo check` after making a code change)
- Test feedback as you develop (`cargo test` after making a code change)
- CI builds

## Cargo and Compiler Configuration

Cargo uses configuration defaults that try to balance several aspects, including debuggability, runtime performance, build performance, binary size and others. This section describes several approaches for changing these defaults that should be designed to maximize build performance.

Common locations to override defaults are:

- [`Cargo.toml` manifest](../../cargo-reference/profiles/defining-and-changing-profiles.md)
  - Available to all developers contributing to your project
  - Limited in what configuration is supported (see [#12738](https://github.com/rust-lang/cargo/issues/12738) for expanding this)
- [`$WORKSPACE_ROOT/.cargo/config.toml` configuration file](../../cargo-reference/configuration/config-files-and-precedence.md)
  - Available to all developers contributing to your project
  - Unlike `Cargo.toml`, this is sensitive to what directory you invoke `cargo` from (see [#2930](https://github.com/rust-lang/cargo/issues/2930))
- [`$CARGO_HOME/.cargo/config.toml` configuration file](../../cargo-reference/configuration/config-files-and-precedence.md)
  - For a developer to control the defaults for their development

Source: [`build-performance`](https://doc.rust-lang.org/1.100.1/cargo/guide/build-performance.html).
