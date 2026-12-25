# Features

- Open when declaring a named flag in `Cargo.toml`, letting it enable others, and testing it in code with `cfg(feature = "...")`. [Features: the `[features]` section](defining-features.md).
- Open when choosing what is enabled without any flags, or when `--no-default-features` and `default-features = false` are involved. [The `default` feature and how to turn it off](default-feature.md).
- Open when a crate should only be compiled when wanted, and its automatic feature name should be kept or hidden. [Optional dependencies and the `dep:` prefix](optional-dependencies.md).
- Open when a dependency needs extra features, or your own feature should pass one on, including the `?` form for optional crates. [Dependency features: enabling them in the declaration or with `package/feature`](dependency-features.md).
- Open when passing `--features`, `--all-features` or `--no-default-features`, or when deciding which sets tests and Clippy should cover. [Command-line feature options and testing feature combinations](command-line-options-and-combinations.md).
- Open when a dependency is built with a feature nobody in your package asked for, or two features cannot be enabled together. [Feature unification across packages, and mutually exclusive features](feature-unification.md).
- Open when features leak between build dependencies, dev-dependencies, platforms and normal builds, or when a crate is built twice. [Feature resolver version 2](resolver-version-two.md).
- Open when designing a feature and an existing crate's solution would help: smaller builds, `no_std`, vendored C code, proc macros or unstable APIs. [Features examples from published crates](examples/INDEX.md).
- Open when `build.rs` must know what is enabled, or a binary or example should be skipped unless a feature is on. [Features in build scripts and the `required-features` of a target](build-scripts-and-required-features.md).
- Open when adding, removing or moving code behind a feature in a minor release. [SemVer compatibility of feature changes](semver-compatibility.md).
- Open when describing a crate's flags for its users, or finding out which ones another crate offers. [Feature documentation and discovery](documentation-and-discovery.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
