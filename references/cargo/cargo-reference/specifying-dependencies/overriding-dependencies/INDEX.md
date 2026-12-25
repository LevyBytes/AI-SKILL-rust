# Overriding dependencies

- Open when choosing between `[patch]`, `paths`, source replacement and a plain Git or path dependency, or asking how the resolver treats an override. [Overriding dependencies: situations and which mechanism fits](when-to-override.md).
- Open when a fix to someone else's crate should be tried inside your own project before it is submitted. [Testing a bugfix in a dependency with a local path](testing-a-bugfix.md).
- Open when your crate already needs a feature that exists only in the dependency's Git repository. [Working with an unpublished minor version](unpublished-minor-version.md).
- Open when a new major version is tested in one part of the graph while other crates keep the old one. [Prepublishing a breaking change of a dependency](prepublishing-a-breaking-change.md).
- Open when looking up the table's syntax for crates.io, another registry or a Git URL, or patching one crate twice. [The `[patch]` section and using `[patch]` with multiple versions](patch-section.md).
- Open when an old manifest contains `[replace]` and its meaning or its successor is needed. [The `[replace]` section, deprecated in favor of `[patch]`](replace-section.md).
- Open when a local checkout should be used for a short time without touching any manifest and its dependencies have not changed. [`paths` overrides in `.cargo/config.toml`](paths-overrides.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
