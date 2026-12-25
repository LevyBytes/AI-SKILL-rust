# Specifying dependencies

- Open when writing `time = "0.1.12"` and asking which releases that range allows, especially below 1.0. [Specifying dependencies from crates.io: version requirement syntax, default and caret requirements](default-and-caret-version-requirements.md).
- Open when a range is narrower or wider than the default, such as `~1.2`, `1.*`, `=1.2.3` or `>=1.2, <1.5`. [Tilde, wildcard, comparison and multiple version requirements](tilde-wildcard-and-comparison-requirements.md).
- Open when using an unpublished revision, a pull request or a fork through `git` with `rev`, `tag` or `branch`. [Specifying dependencies from `git` repositories: commit, branch, tag, submodules and private access](git-dependencies.md).
- Open when splitting a crate into sub-crates in one repository, or when publishing fails because a dependency has only a local path. [Specifying path dependencies](path-dependencies.md).
- Open when combining `version` with `git` or `path` so that local builds use the source and the published crate uses the registry. [The role of the `version` key and multiple locations](version-key-with-git-or-path.md).
- Open when a crate comes from a company registry and needs the `registry` key. [Specifying dependencies from other registries](dependencies-from-other-registries.md).
- Open when a published dependency should be replaced by a fork, a local checkout or an unreleased version in the whole graph. [Overriding dependencies](overriding-dependencies/INDEX.md).
- Open when crates.io or a Git source should be served from a mirror, a vendored directory or a local registry. [Source replacement](source-replacement/INDEX.md).
- Open when asking why Cargo selected a version, built a crate twice, or cannot find versions that fit together. [Dependency resolution](dependency-resolution/INDEX.md).
- Open when depending on an alpha or beta such as `1.0.0-alpha`, or when Cargo picks an unexpected one. [Pre-releases in version requirements](pre-releases.md).
- Open when a version ends in `+something`, or when considering `<2.4` or `=1.2.3` and the conflicts that may cause. [Version metadata and cautions about upper bounds](version-metadata-and-upper-bounds.md).
- Open when a crate is needed only on Windows, Unix or one architecture, or when `cfg(feature)` there has no effect. [Platform specific dependencies under `[target.'cfg(...)'.dependencies]`](platform-specific-dependencies.md).
- Open when tests, examples or benchmarks need a crate that normal builds should not pull in. [Development dependencies: `[dev-dependencies]`](development-dependencies.md).
- Open when `build.rs` needs a crate, for every host or only one, and the library may need the same crate too. [Build dependencies: `[build-dependencies]`](build-dependencies.md).
- Open when switching off `default-features` and picking single ones in the declaration. [Choosing features of a dependency](choosing-features.md).
- Open when using two versions of one crate, two crates with the same name or a shorter name in code. [Renaming dependencies in `Cargo.toml` with `package`](renaming-dependencies.md).
- Open when a member should take its version from `[workspace.dependencies]` and add features or `optional`. [Inheriting a dependency from a workspace with `workspace = true`](inheriting-from-a-workspace.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
