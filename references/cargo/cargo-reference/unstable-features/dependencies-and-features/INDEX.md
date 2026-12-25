# Unstable: dependencies, resolution and features

- Open when many Cargo runs should save network time by not refreshing the registry or not fetching crates for tests. [`-Z no-index-update` and `-Z avoid-dev-deps`: skipping downloads](no-index-update-and-avoid-dev-deps.md).
- Open when CI should prove that the lower bounds in `Cargo.toml` are correct by resolving to the oldest allowed releases. [`-Z minimal-versions` and `-Z direct-minimal-versions`](minimal-versions-and-direct-minimal-versions.md).
- Open when the `exported_private_dependencies` lint should report types of a dependency that leak into the API. [`public-dependency`: marking dependencies as public or private](public-dependency.md).
- Open when checking which parts of RFC 2495, such as `--update-rust-version`, are done or unimplemented. [`msrv-policy`: what remains of the MSRV-aware features](msrv-policy.md).
- Open when testing an alpha of a dependency without changing its version requirement. [`-Z prerelease`: selecting a pre-release with `cargo update --precise`](prerelease.md).
- Open when a package should depend on a `bin`, `cdylib` or `staticlib` that another crate builds, with `-Z bindeps`. [`artifact-dependencies`: dependency declarations with `artifact`, `target` and `lib`](declaring-artifact-dependencies.md).
- Open when code or `build.rs` needs the path of a built file from `CARGO_BIN_FILE_*` or `CARGO_CDYLIB_FILE_*`. [`artifact-dependencies`: environment variables and examples](using-built-artifacts.md).
- Open when many local dependencies share a long prefix, or should be found relative to the workspace. [Path bases: named base directories for `path` dependencies](path-bases.md).
- Open when features should be merged for the whole workspace, only the selected packages or each package alone. [`-Z feature-unification`: the `resolver.feature-unification` key](feature-unification.md).
- Open when recreating the dependency versions that existed at a past date. [`cargo generate-lockfile --publish-time`: ignoring newer releases](lockfile-publish-time.md).
- Open when a crate should state which standard library crates it needs, for example optionally. [`builtin-dependencies`: declaring `std`, `core` or `alloc` in `[dependencies]`](builtin-dependencies.md).
- Open when a `[features]` entry needs a description that tools can show. [`feature-metadata`: table syntax and `doc` text for features](feature-metadata.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
