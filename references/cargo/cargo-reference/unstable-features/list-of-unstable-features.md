# List of unstable features by area

* Unstable-specific features
    * [-Z allow-features](allow-features.md) --- Provides a way to restrict which unstable features are used.
* Build scripts and linking
    * [Metabuild](build-scripts-and-host/metabuild.md) --- Provides declarative build scripts.
    * [Multiple Build Scripts](build-scripts-and-host/multiple-build-scripts.md) --- Allows use of multiple build scripts.
    * [Any Build Script Metadata](build-scripts-and-host/any-build-script-metadata.md) --- Allow any build script to specify env vars via `cargo::metadata=key=value`
* Resolver and features
    * [no-index-update](dependencies-and-features/no-index-update-and-avoid-dev-deps.md#no-index-update) --- Prevents cargo from updating the index cache.
    * [avoid-dev-deps](dependencies-and-features/no-index-update-and-avoid-dev-deps.md#avoid-dev-deps) --- Prevents the resolver from including dev-dependencies during resolution.
    * [minimal-versions](dependencies-and-features/minimal-versions-and-direct-minimal-versions.md#minimal-versions) --- Forces the resolver to use the lowest compatible version instead of the highest.
    * [direct-minimal-versions](dependencies-and-features/minimal-versions-and-direct-minimal-versions.md#direct-minimal-versions) - Forces the resolver to use the lowest compatible version instead of the highest.
    * [public-dependency](dependencies-and-features/public-dependency.md) --- Allows dependencies to be classified as either public or private.
    * [msrv-policy](dependencies-and-features/msrv-policy.md) --- MSRV-aware resolver and version selection
    * [prerelease](dependencies-and-features/prerelease.md) --- Allows pre-release versions to be selected with `update --precise`
    * [sbom](output-and-reports/build-data-for-other-tools.md#sbom) --- Generates SBOM pre-cursor files for compiled artifacts
    * [feature-unification](dependencies-and-features/feature-unification.md) --- Enable new feature unification modes in workspaces
    * [lockfile-publish-time](dependencies-and-features/lockfile-publish-time.md) --- Limit resolver to packages older than the specified time
* Output behavior
    * [artifact-dir](output-and-reports/artifact-paths-and-names.md#artifact-dir) --- Adds a directory where artifacts are copied to.
    * [Different binary name](output-and-reports/artifact-paths-and-names.md#different-binary-name) --- Assign a name to the built binary that is separate from the crate name.
    * [root-dir](output-and-reports/artifact-paths-and-names.md#root-dir) --- Controls the root directory relative to which paths are printed
* Compile behavior
    * [mtime-on-use](checksum-freshness-and-dependency-tracking.md#mtime-on-use) --- Updates the last-modified timestamp on every dependency every time it is used, to provide a mechanism to delete unused artifacts.
    * [build-std](compiler-and-profile-settings/build-std.md#build-std) --- Builds the standard library instead of using pre-built binaries.
    * [build-std-features](compiler-and-profile-settings/build-std.md#build-std-features) --- Sets features to use with the standard library.
    * [binary-dep-depinfo](checksum-freshness-and-dependency-tracking.md#binary-dep-depinfo) --- Causes the dep-info file to track binary dependencies.
    * [checksum-freshness](checksum-freshness-and-dependency-tracking.md#checksum-freshness) --- When passed, the decision as to whether a crate needs to be rebuilt is made using file checksums instead of the file mtime.
    * [panic-abort-tests](compiler-and-profile-settings/panic-abort-tests.md) --- Allows running tests with the "abort" panic strategy.
    * [host-config](build-scripts-and-host/host-config-and-target-applies-to-host.md#host-config) --- Allows setting `[target]`-like configuration settings for host build targets.
    * [embed-metadata](compiler-and-profile-settings/embed-metadata.md) --- If set to `no`, cargo will pass `-Zembed-metadata=no` to the compiler, which avoid embedding metadata into rlib and dylib artifacts, to save disk space.
    * [target-applies-to-host](build-scripts-and-host/host-config-and-target-applies-to-host.md#target-applies-to-host) --- Alters whether certain flags will be passed to host build targets.
    * [gc](cache-garbage-collection-and-fine-grain-locking.md#gc) --- Global cache garbage collection.
    * [open-namespaces](open-namespaces.md) --- Allow multiple packages to participate in the same API namespace
    * [panic-immediate-abort](compiler-and-profile-settings/panic-immediate-abort.md) --- Passes `-Cpanic=immediate-abort` to the compiler.
    * [compile-time-deps](output-and-reports/artifact-paths-and-names.md#compile-time-deps) --- Perma-unstable feature for rust-analyzer
    * [fine-grain-locking](cache-garbage-collection-and-fine-grain-locking.md#fine-grain-locking) --- Use fine grain locking instead of locking the entire build cache
    * [json-target-spec](compiler-and-profile-settings/json-target-spec.md) --- Allows the use of `.json` custom target specs.
    * [hint-msrv](compiler-and-profile-settings/hint-msrv.md) --- Allows Cargo to set `-Zhint-msrv`
* rustdoc
    * [rustdoc-map](rustdoc/rustdoc-map.md) --- Provides mappings for documentation to link to external sites like [docs.rs](https://docs.rs/).
    * [scrape-examples](rustdoc/scrape-examples.md) --- Shows examples within documentation.
    * [output-format](rustdoc/output-format-depinfo-and-mergeable-info.md#output-format-for-rustdoc) --- Allows documentation to also be emitted in the experimental [JSON format](https://doc.rust-lang.org/nightly/nightly-rustc/rustdoc_json_types/).
    * [rustdoc-depinfo](rustdoc/output-format-depinfo-and-mergeable-info.md#rustdoc-depinfo) --- Use dep-info files in rustdoc rebuild detection.
    * [rustdoc-mergeable-info](rustdoc/output-format-depinfo-and-mergeable-info.md#rustdoc-mergeable-info) --- Use rustdoc mergeable cross-crate-info files.
* `Cargo.toml` extensions
    * [Profile `rustflags` option](compiler-and-profile-settings/profile-rustflags.md#profile-rustflags-option) --- Passed directly to rustc.
    * [Profile `hint-mostly-unused` option](compiler-and-profile-settings/profile-hint-mostly-unused.md#profile-hint-mostly-unused-option) --- Hint that a dependency is mostly unused, to optimize compilation time.
    * [codegen-backend](compiler-and-profile-settings/codegen-backend.md) --- Select the codegen backend used by rustc.
    * [per-package-target](compiler-and-profile-settings/per-package-target.md) --- Sets the `--target` to use for each individual package.
    * [artifact dependencies](dependencies-and-features/declaring-artifact-dependencies.md#artifact-dependencies) --- Allow build artifacts to be included into other build artifacts and build them for different targets.
    * [Profile `trim-paths` option](compiler-and-profile-settings/trim-paths.md#profile-trim-paths-option) --- Control the sanitization of file paths in build outputs.
    * [path bases](dependencies-and-features/path-bases.md) --- Named base directories for path dependencies.
    * [feature-metadata](dependencies-and-features/feature-metadata.md) --- Table syntax for feature definitions.
    * [`unstable-editions`](unstable-editions-and-fix-edition.md#unstable-editions) --- Allows use of editions that are not yet stable.
    * [builtin-dependencies](dependencies-and-features/builtin-dependencies.md) --- Allow specifying dependencies on standard library crates.
* Information and metadata
    * [unit-graph](output-and-reports/build-data-for-other-tools.md#unit-graph) --- Emits JSON for Cargo's internal graph structure.
    * [`cargo rustc --print`](output-and-reports/build-data-for-other-tools.md#rustc---print) --- Calls rustc with `--print` to display information from rustc.
    * [Build analysis](output-and-reports/build-analysis-timings-and-messages.md#build-analysis) --- Record and persist detailed build metrics across runs, with new commands to query past builds.
    * [`rustc-unicode`](output-and-reports/build-analysis-timings-and-messages.md#rustc-unicode) --- Enables `rustc`'s unicode error format in Cargo's error messages
* Configuration
    * [`cargo config`](output-and-reports/build-data-for-other-tools.md#cargo-config) --- Adds a new subcommand for viewing config files.
* Registries
    * [publish-timeout](publish-timeout.md) --- Controls the timeout between uploading the crate and being available in the index
* Other
    * [gitoxide](gitoxide-and-shallow-fetches.md#gitoxide) --- Use `gitoxide` instead of `git2` for a set of operations.
    * [script](script-and-single-file-packages.md#script) --- Enable support for single-file `.rs` packages.
    * [native-completions](native-completions.md) --- Move cargo shell completions to native completions.
    * [Package message format](output-and-reports/build-analysis-timings-and-messages.md#package-message-format) --- Message format for `cargo package`.
    * [`fix-edition`](unstable-editions-and-fix-edition.md#fix-edition) --- A permanently unstable edition migration helper.
    * [Plumbing subcommands](https://github.com/crate-ci/cargo-plumbing) --- Low, level commands that act as APIs for Cargo, like `cargo metadata`

Source: [`unstable`](https://doc.rust-lang.org/1.100.1/cargo/reference/unstable.html#list-of-unstable-features).
