# Cargo FAQ

- Open when comparing a central registry with fetching packages directly from Git hosting. [Is the plan to use GitHub as a package repository, and why build crates.io?](github-as-a-package-repository.md).
- Open when a project mixes languages or another build tool should call Cargo. [Will Cargo work with C code, and inside `make` or `ninja`?](c-code-make-and-ninja.md).
- Open when checking which operating systems and per-platform settings are supported. [Does Cargo handle multi-platform packages or cross-compilation, and does it work on Windows?](cross-compilation-and-windows.md).
- Open when looking for an equivalent of environment-specific settings and dependencies from other package managers. [Does Cargo support environments, like `production` or `test`?](production-and-test-environments.md).
- Open when deciding whether a library or a binary should commit its lock file, and how that affects users and CI. [Why have `Cargo.lock` in version control?](cargo-lock-in-version-control.md).
- Open when crates.io rejects a wildcard requirement. [Can libraries use `*` as a version for their dependencies?](wildcard-dependency-versions.md).
- Open when a lowercase `cargo.toml` is not recognized, or the capital letter needs an explanation. [Why `Cargo.toml` and not another file name?](why-the-file-is-named-cargo-toml.md).
- Open when builds must not touch the network, with `--offline`, `--frozen`, `cargo fetch` or vendoring. [How can Cargo work offline?](working-offline.md).
- Open when nothing changed but crates compile again, and the fingerprint log should show the reason. [Why is Cargo rebuilding my code?](why-is-cargo-rebuilding-my-code.md).
- Open when the error says that Cargo failed to select a version which could resolve the conflict. [What does "version conflict" mean and how to resolve it?](version-conflicts.md).
- Open when the `target` directory fills the disk and debug info, incremental data or old cache entries are suspects. [Why does my build take up so much space?](why-the-target-directory-is-large.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
