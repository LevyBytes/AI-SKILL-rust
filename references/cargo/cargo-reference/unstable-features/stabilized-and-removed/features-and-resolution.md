# Stabilized feature and resolver options, and the removed `cargo update --breaking`

## Features

The `-Z features` flag has been stabilized in the 1.51 release.
See [feature resolver version 2](../../features/resolver-version-two.md#feature-resolver-version-2)
for more information on using the new feature resolver.

## package-features

The `-Z package-features` flag has been stabilized in the 1.51 release.
See the [resolver version 2 command-line flags](../../features/resolver-version-two.md#resolver-version-2-command-line-flags)
for more information on using the features CLI options.

## Resolver

The `resolver` feature in `Cargo.toml` has been stabilized in the 1.51 release.
See the [resolver versions](../../specifying-dependencies/dependency-resolution/resolver-versions.md) for more
information about specifying resolvers.

## Namespaced features

Namespaced features has been stabilized in the 1.60 release.
See the [Features chapter](../../features/optional-dependencies.md) for more information.

## Weak dependency features

Weak dependency features has been stabilized in the 1.60 release.
See the [Features chapter](../../features/dependency-features.md) for more information.

## lockfile-path

Support for `resolver.lockfile-path` config field has been stabilized in Rust 1.97.0.

## update-breaking

The `cargo update -Zunstable-options --breaking` flag has been removed in 1.99-nightly.
See <https://github.com/rust-lang/cargo/pull/17333> for the reason for its removal.

## min-publish-age

Minimum publish-age configuration for dependency resolution was stabilized in Rust 1.100.
See the [minimum publish-age configuration](../../configuration/network-and-registries/registry-table.md#registryglobal-min-publish-age)
and [resolver behavior](../../specifying-dependencies/dependency-resolution/publish-age-and-yanked-versions.md#publish-age) for more information.

Source: [`unstable`](https://doc.rust-lang.org/1.100.1/cargo/reference/unstable.html#features).
