# Cargo feature selection: `--features`, `--all-features` and `--no-default-features`

Commands with these options: `bench`, `build`, `check`, `doc`, `fix`, `run`, `rustc`, `rustdoc`, `test`, `metadata`, `tree`, `install`, `package`, `publish`.

The feature flags allow you to control which features are enabled. When no
feature options are given, the `default` feature is activated for every
selected package.

See [the features documentation](../../cargo-reference/features/command-line-options-and-combinations.md#command-line-feature-options)
for more details.

**`-F` *features***, **`--features` *features***

Space or comma separated list of features to activate. Features of workspace
members may be enabled with `package-name/feature-name` syntax. This flag may
be specified multiple times, which enables all specified features.

**`--all-features`**

Activate all available features of all selected packages.

**`--no-default-features`**

Do not activate the `default` feature of the selected packages.

Source: [`cargo-build`](https://doc.rust-lang.org/1.100.1/cargo/commands/cargo-build.html#feature-selection).
