# Adding a new target

- Open when writing the target JSON and registering it in `rustc_target` and bootstrap's `STAGE0_MISSING_TARGETS`. [Adding a new target: creating a target specification](creating-a-target-specification.md).
- Open when the platform needs a different LLVM than the one shipped, or bootstrap should use a local `llvm-config`. [Specifying a new LLVM: a fork or a pre-built copy](specifying-a-new-llvm.md).
- Open when a dependency of the compiler does not support the platform yet and an unreleased version must be used through `[patch]`. [Patching crates such as `libc` and `cc`](patching-crates.md).
- Open when the target specification exists and a host compiler for that platform should be built with `./x install`. [Cross-compiling `rustc` for a new target](cross-compiling-rustc-for-the-target.md).
- Open when a cross-compiled platform should get its own native toolchain through rustup. [Promoting a target from tier 2 (target) to tier 2 (host)](tier-two-target-to-tier-two-host.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
