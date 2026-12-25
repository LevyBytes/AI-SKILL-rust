# The manifest format: list of all sections and fields

The `Cargo.toml` file for each package is called its *manifest*. It is written
in the [TOML](https://toml.io/) format. It contains metadata that is needed to compile the package. Checkout
the `cargo locate-project` section for more detail on how cargo finds the manifest file.

Every manifest file consists of the following sections:

* [`cargo-features`](../unstable-features/enabling-unstable-features.md) --- Unstable, nightly-only features.
* [`[package]`](name-version-and-authors.md) --- Defines a package.
  * [`name`](name-version-and-authors.md#the-name-field) --- The name of the package.
  * [`version`](name-version-and-authors.md#the-version-field) --- The version of the package.
  * [`authors`](name-version-and-authors.md#the-authors-field) --- The authors of the package.
  * [`edition`](edition-field.md#the-edition-field) --- The Rust edition.
  * [`rust-version`](rust-version/field-and-its-uses.md) --- The minimal supported Rust version.
  * [`description`](description-readme-keywords-and-categories.md#the-description-field) --- A description of the package.
  * [`documentation`](documentation-homepage-and-repository.md#the-documentation-field) --- URL of the package documentation.
  * [`readme`](description-readme-keywords-and-categories.md#the-readme-field) --- Path to the package's README file.
  * [`homepage`](documentation-homepage-and-repository.md#the-homepage-field) --- URL of the package homepage.
  * [`repository`](documentation-homepage-and-repository.md#the-repository-field) --- URL of the package source repository.
  * [`license`](license-and-license-file.md#the-license-and-license-file-fields) --- The package license.
  * [`license-file`](license-and-license-file.md#the-license-and-license-file-fields) --- Path to the text of the license.
  * [`keywords`](description-readme-keywords-and-categories.md#the-keywords-field) --- Keywords for the package.
  * [`categories`](description-readme-keywords-and-categories.md#the-categories-field) --- Categories of the package.
  * [`workspace`](workspace-field.md) --- Path to the workspace for the package.
  * [`build`](build-and-links.md#the-build-field) --- Path to the package build script.
  * [`links`](build-and-links.md#the-links-field) --- Name of the native library the package links with.
  * [`exclude`](exclude-and-include.md) --- Files to exclude when publishing.
  * [`include`](exclude-and-include.md) --- Files to include when publishing.
  * [`publish`](publish-field.md) --- Can be used to prevent publishing the package.
  * [`metadata`](metadata-table.md) --- Extra settings for external tools.
  * [`default-run`](default-run.md) --- The default binary to run by [`cargo run`](../../cargo-commands/build-commands/cargo-run/cargo-run-description.md).
  * [`autolib`](cargo-targets/target-auto-discovery.md) --- Disables library auto discovery.
  * [`autobins`](cargo-targets/target-auto-discovery.md) --- Disables binary auto discovery.
  * [`autoexamples`](cargo-targets/target-auto-discovery.md) --- Disables example auto discovery.
  * [`autotests`](cargo-targets/target-auto-discovery.md) --- Disables test auto discovery.
  * [`autobenches`](cargo-targets/target-auto-discovery.md) --- Disables bench auto discovery.
  * [`resolver`](../specifying-dependencies/dependency-resolution/resolver-versions.md) --- Sets the dependency resolver to use.
* Target tables: (see [configuration](cargo-targets/target-tables-name-path-and-edition.md) for settings)
  * [`[lib]`](cargo-targets/library-and-binaries.md#library) --- Library target settings.
  * [`[[bin]]`](cargo-targets/library-and-binaries.md#binaries) --- Binary target settings.
  * [`[[example]]`](cargo-targets/examples.md) --- Example target settings.
  * [`[[test]]`](cargo-targets/tests.md) --- Test target settings.
  * [`[[bench]]`](cargo-targets/benchmarks.md) --- Benchmark target settings.
* Dependency tables:
  * [`[dependencies]`](../specifying-dependencies/default-and-caret-version-requirements.md) --- Package library dependencies.
  * [`[dev-dependencies]`](../specifying-dependencies/development-dependencies.md) --- Dependencies for examples, tests, and benchmarks.
  * [`[build-dependencies]`](../specifying-dependencies/build-dependencies.md) --- Dependencies for build scripts.
  * [`[target]`](../specifying-dependencies/platform-specific-dependencies.md) --- Platform-specific dependencies.
* [`[badges]`](badges-section.md#the-badges-section) --- Badges to display on a registry.
* [`[features]`](../features/defining-features.md) --- Conditional compilation features.
* [`[lints]`](lints-section.md#the-lints-section) --- Configure linters for this package.
* [`[hints]`](hints-section.md#the-hints-section) --- Provide hints for compiling this package.
* [`[patch]`](../specifying-dependencies/overriding-dependencies/patch-section.md#the-patch-section) --- Override dependencies.
* [`[replace]`](../specifying-dependencies/overriding-dependencies/replace-section.md) --- Override dependencies (deprecated).
* [`[profile]`](../profiles/defining-and-changing-profiles.md) --- Compiler settings and optimizations.
* [`[workspace]`](../workspaces/root-package-and-virtual-manifest.md) --- The workspace definition.

## Dependency sections

See the [specifying dependencies page](../specifying-dependencies/default-and-caret-version-requirements.md) for
information on the `[dependencies]`, `[dev-dependencies]`,
`[build-dependencies]`, and target-specific `[target.*.dependencies]` sections.

## The `[profile.*]` sections

The `[profile]` tables provide a way to customize compiler settings such as
optimizations and debug settings. See [the Profiles chapter](../profiles/defining-and-changing-profiles.md) for
more detail.

Source: [`manifest`](https://doc.rust-lang.org/1.100.1/cargo/reference/manifest.html).
