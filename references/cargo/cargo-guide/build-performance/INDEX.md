# Optimizing build performance

- Open when starting to speed up compilation and deciding which workflow to measure and whether an override belongs in `Cargo.toml` or `.cargo/config.toml`. [Optimizing build performance: Cargo and compiler configuration and where to put it](where-to-override-build-defaults.md).
- Open when faster code generation and linking matter more than a full debugger experience, with `line-tables-only` for local crates. [Reduce amount of generated debug information in the `dev` profile](less-debug-information.md).
- Open when a nightly toolchain may trade runtime speed and some platform support for quicker machine code generation. [Use an alternative codegen backend: Cranelift for development builds](cranelift-codegen-backend.md).
- Open when nightly `rustflags` are acceptable and `cargo check` and `cargo build` should use several threads per crate. [Enable the experimental parallel frontend with `-Zthreads`](parallel-frontend.md).
- Open when linking dominates incremental rebuilds and `.cargo/config.toml` should name a faster program for that step. [Use an alternative linker: LLD, mold or wild](alternative-linker.md).
- Open when dependencies are rebuilt each time a different workspace member is selected with `-p`. [Resolve features for the whole workspace with `resolver.feature-unification`](workspace-feature-unification.md).
- Open when the dependency tree compiles things the package never uses and they should be found and removed. [Reducing built code: unused dependencies and unused features](reducing-built-code.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
