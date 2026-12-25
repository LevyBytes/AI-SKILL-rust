# Configuration with `.cargo/config.toml`

- Open when deciding where to put `config.toml`, or when values from the project, a parent directory and the home directory are merged. [Configuration: hierarchical structure of config files and which value wins](config-files-and-precedence.md).
- Open when looking for the complete example file of all settings, or for what angle brackets in `target.<tuple>` stand for. [Configuration format and how configuration keys are written](format-and-key-notation.md).
- Open when turning a dotted key into a variable name, for example to set it in CI, or when a variable does not reach a key. [Environment variables for configuration keys: `CARGO_FOO_BAR`](environment-variables.md).
- Open when one invocation needs a different value, given as `KEY=VALUE` or as a file, and the shell quoting is unclear. [Command-line overrides with `--config`](command-line-overrides.md).
- Open when several projects share settings, or when a large `config.toml` is split into required and optional parts. [Including extra configuration files with `include`](include-extra-files.md).
- Open when a relative path in `config.toml` points to the wrong directory, or a tool such as a runner needs its own arguments. [Config-relative paths and executable paths with arguments](paths-and-executables-in-values.md).
- Open when configuration concerns proxies, certificates, offline work, registry URLs, tokens or replaced sources. [Network and registries: `[http]`, `[net]`, `[registries]`, `[registry]` and `[source]`](network-and-registries/INDEX.md).
- Open when configuration should choose the compiler, wrapper, flags, target platform, linker, runner, output directory or profile values. [Compiler settings: `[build]`, `[target]`, `[profile]` and `[env]`](compiler-settings/INDEX.md).
- Open when a local copy of a crate should replace a dependency without changing the project's `Cargo.toml`. [Overriding dependencies from configuration: `paths` and `[patch]`](paths-and-patch.md).
- Open when defining your own subcommand abbreviation, or asking what `cargo b`, `cargo t` or `cargo rm` stand for. [`[alias]`: shortcuts for Cargo commands](alias.md).
- Open when `cargo doc --open` should start a particular program instead of the system's default. [`[doc]` table: `doc.browser`](doc-browser.md).
- Open when `cargo new` should create no Git repository, or a Mercurial, Pijul or Fossil one, by default. [`[cargo-new]` table: `cargo-new.vcs`](cargo-new-defaults.md).
- Open when the message about code that a later compiler will reject should always or never be shown. [`[future-incompat-report]` table: how often the notice appears](future-incompat-report.md).
- Open when downloaded crates disappear from the Cargo home after months, or when `cache.auto-clean-frequency` should change that. [`[cache]`: automatic cleaning of the global cache](cache-auto-clean.md).
- Open when `cargo install` should put executables somewhere other than the Cargo home. [`[install]` table: `install.root`](install-root.md).
- Open when local resolution should prefer versions that support your toolchain, avoid freshly published ones or use a `Cargo.lock` elsewhere. [`[resolver]`: lock file path, incompatible Rust versions and publish age](resolver.md).
- Open when terminal or CI output should be quieter, uncolored or without a progress display. [`[term]`: verbosity, color, hyperlinks, Unicode and progress bar](term.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
