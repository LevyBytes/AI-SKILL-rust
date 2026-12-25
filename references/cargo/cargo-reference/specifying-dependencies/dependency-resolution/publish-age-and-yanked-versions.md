# Versions the resolver skips: publish age and yanked versions

## Publish age

Versions with a publish time newer than the configured [`min-publish-age`](../../configuration/network-and-registries/registry-table.md#registryglobal-min-publish-age)
are considered pubtime-incompatible.
When [`resolver.incompatible-publish-age`](../../configuration/resolver.md#resolverincompatible-publish-age) is set to `deny`,
the resolver will ignore these versions
unless they already exist in the `Cargo.lock` file.
Setting the config to `allow` would disable the check,
which if combined with `cargo update --precise`,
cargo would pull in a specific version and its transitive dependencies.

## Yanked versions

[Yanked releases](../../../cargo-guide/publishing-on-crates-io/yanking-versions-and-managing-owners.md#cargo-yank) are those that are marked that they should not be
used. When the resolver is building the graph, it will ignore all yanked
releases unless they already exist in the `Cargo.lock` file or are explicitly
requested by the [`--precise`](../../../cargo-commands/manifest-commands/cargo-update-command.md) flag of `cargo update`.

Source: [`resolver`](https://doc.rust-lang.org/1.100.1/cargo/reference/resolver.html#publish-age).
