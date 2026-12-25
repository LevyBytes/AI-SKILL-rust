# Troubleshooting dependency resolution

- Open when tracing who pulls in a crate with `cargo tree --invert` and `--edges features`. [Why was a dependency included, and why was a feature on it enabled?](why-a-dependency-or-feature-is-included.md).
- Open when `cargo tree --duplicates` lists one crate in two versions and they should become one. [Unexpected dependency duplication](unexpected-duplication.md).
- Open when `cargo update` leaves a crate behind and the `CARGO_LOG` output of the resolver should explain it. [Why wasn't a newer version selected?](why-a-newer-version-was-not-selected.md).
- Open when an update to a dependency's point release stops compilation and a workaround is needed until it is yanked. [SemVer-breaking patch release breaks the build](breaking-patch-release.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
