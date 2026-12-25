# Why does my build take up so much space?

Cargo trades off disk space for faster builds including:

- Maintaining a [cache](../cargo-reference/build-cache.md) of intermediate build artifacts to avoid rebuilding everything when making changes to one package
- Maintaining distinct [cache](../cargo-reference/build-cache.md) entries for different combinations of toolchain versions, package versions, features, etc to avoid rebuilding packages when switching back and forth between configurations
- Enabling [incremental compilation](../cargo-reference/profiles/incremental.md) for local packages for faster rebuilds for the package that changed
- Enabling [debuginfo](../cargo-reference/profiles/debug-split-debuginfo-and-strip.md#debug) in the [`dev` profile](../cargo-reference/profiles/default-settings-of-built-in-profiles.md#dev) in case you use a debugger

Source: [`faq`](https://doc.rust-lang.org/1.100.1/cargo/faq.html#why-does-my-build-take-up-so-much-space).
