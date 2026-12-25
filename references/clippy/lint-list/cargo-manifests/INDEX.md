# `Cargo.toml` dependencies, features and metadata

- Open when Clippy reports `clippy::wildcard_dependencies`, which flags a dependency declared with the version `"*"`, which accepts any release. [`clippy::wildcard_dependencies` (cargo)](wildcard-dependencies-lint.md).
- Open when Clippy reports `clippy::multiple_crate_versions`, which flags a dependency tree that contains more than one version of a crate. [`clippy::multiple_crate_versions` (cargo)](multiple-crate-versions-lint.md).
- Open when Clippy reports `clippy::cargo_common_metadata`, which flags a `Cargo.toml` that lacks common package metadata such as a description, a license or a repository. [`clippy::cargo_common_metadata` (cargo)](cargo-common-metadata-lint.md).
- Open when Clippy reports `clippy::redundant_feature_names`, which flags feature names with prefix `use-`, `with-` or suffix `-support`. [`clippy::redundant_feature_names` (cargo)](redundant-feature-names-lint.md).
- Open when Clippy reports `clippy::negative_feature_names`, which flags feature names that start with `no-` or `not-`. [`clippy::negative_feature_names` (cargo)](negative-feature-names-lint.md).
- Open when Clippy reports `clippy::lint_groups_priority`, which flags lint groups in the `[lints]` table of `Cargo.toml` with the same priority as single lints. [`clippy::lint_groups_priority` (correctness)](lint-groups-priority-lint.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
