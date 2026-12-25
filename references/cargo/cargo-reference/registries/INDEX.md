# Registries

- Open when a dependency comes from a company registry and its index URL belongs in `.cargo/config.toml`. [Registries: using an alternate registry](using-an-alternate-registry.md).
- Open when running `cargo login` and `cargo publish` with `--registry`, or restricting a package to it with the `publish` field. [Publishing to an alternate registry](publishing-to-an-alternate-registry.md).
- Open when an index URL needs the `sparse+` prefix, or when updating the crates.io index is slow. [Registry protocols: `git` and `sparse`](registry-protocols.md).
- Open when choosing where registry tokens are stored, or when writing a credential provider that talks to Cargo. [Registry authentication](authentication/INDEX.md).
- Open when implementing or mirroring a registry server and needing the index format or the HTTP endpoints Cargo calls. [Running a registry: index and web API](running-a-registry/INDEX.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
