# Features in build scripts and the `required-features` of a target

## Build scripts

[Build scripts](../build-scripts/overview-and-life-cycle.md) can detect which features are enabled on the package by
inspecting the `CARGO_FEATURE_<name>` environment variable, where `<name>` is
the feature name converted to uppercase and `-` converted to `_`.

## Required features

The [`required-features` field](../the-manifest-format/cargo-targets/required-features.md) can be used to disable specific [Cargo
targets](../the-manifest-format/cargo-targets/library-and-binaries.md) if a feature is not enabled. See the linked documentation for more
details.

Source: [`features`](https://doc.rust-lang.org/1.100.1/cargo/reference/features.html#build-scripts).
