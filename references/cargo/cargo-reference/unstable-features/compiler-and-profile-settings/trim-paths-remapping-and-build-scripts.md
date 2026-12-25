# Remapping rules of `trim-paths` and its environment variables for build scripts

## Remapping rules

The exact remap path prefixes are unspecified and may change across Cargo versions.
Tools that map paths embedded in artifacts back to local sources
should consume [unremap files](trim-paths-unremap-files.md) instead of interpreting these prefixes.

If `trim-paths` is not `"none"`,
then the following paths are sanitized if they appear in a selected scope:

1. Path to the source files of the standard and core library (sysroot) will begin with `/rustc/<rustc commit hash>`,
   e.g. `/home/username/.rustup/toolchains/nightly-x86_64-unknown-linux-gnu/lib/rustlib/src/rust/library/core/src/result.rs` ->
   `/rustc/fe72845f7bb6a77b9e671e6a4f32fe714962cec4/library/core/src/result.rs`
2. Path to a local package within the workspace will begin with `.`,
   which replaces the workspace root,
   e.g. `/home/username/crate/src/lib.rs` -> `./src/lib.rs`.
   This also covers path dependencies located inside the workspace directory.
3. Path to a registry dependency will begin with `/cargo/registry/<registry id>`,
   which replaces the registry's extraction directory,
   e.g. `/home/username/.cargo/registry/src/index.crates.io-6f17d22d3f0a95d1/foo-0.1.0/src/lib.rs` ->
   `/cargo/registry/6f17d22d3f0a95d1/foo-0.1.0/src/lib.rs`.
4. Path to a git dependency will begin with `/cargo/git/<git source id>/<revision>`,
   which replaces the checkout directory.
   `<revision>` is a prefix of the resolved commit ID recorded in the lockfile.
5. Path to a path dependency outside the workspace will be replaced with
   `/cargo/deps/<package name>-<package version>`.
6. Path into the build directory, for example `OUT_DIR` generated sources,
   will begin with `/cargo/build-dir`.

`<registry id>` and `<git source id>` are opaque stable hashes of the dependency's source.

Vendored copies of registry or git dependencies
(via [source replacement](../../specifying-dependencies/source-replacement/when-to-replace-a-source.md))
are sanitized by their file location instead,
like workspace paths when inside the workspace directory,
otherwise like path dependencies.

## Environment variable

*as a new entry of ["Environment variables Cargo sets for build scripts"](../../environment-variables/variables-set-for-crates.md#environment-variables-cargo-sets-for-crates)*

* `CARGO_TRIM_PATHS_SCOPE` --- The value of `trim-paths` profile option.
    If the build script introduces absolute paths to built artifacts (such as by invoking a compiler),
    the user may request them to be sanitized in different types of artifacts.
    Common paths requiring sanitization include `OUT_DIR`, `CARGO_MANIFEST_DIR` and `CARGO_MANIFEST_PATH`,
    plus any other introduced by the build script, such as include directories.
    > [!NOTE]
    > For forward compatibility,
    > build scripts should accept a comma-separated list of scopes.
* `CARGO_TRIM_PATHS_REMAP` --- The `<from>=<to>` path remap pairs Cargo passes to the compiler,
    joined by the platform path separator.
    Empty when `trim-paths` is `"none"`.
    Build scripts can forward these mappings to C/C++ compilers and other tools,
    for example via `cc`'s `-ffile-prefix-map`,
    to sanitize paths consistently with the rest of the build.

Source: [`unstable`](https://doc.rust-lang.org/1.100.1/cargo/reference/unstable.html#remapping-rules).
