# Coverage instrumentation: recommended `bootstrap.toml` settings

When working on the coverage instrumentation code, it is usually necessary to
**enable the profiler runtime** by setting `profiler = true` in `[build]`.
This allows the compiler to produce instrumented binaries, and makes it possible
to run the full coverage test suite.

Enabling debug assertions in the compiler and in LLVM is recommended, but not mandatory.

```toml
# Similar to the "compiler" profile, but also enables debug assertions in LLVM.
# These assertions can detect malformed coverage mappings in some cases.
profile = "codegen"

# IMPORTANT: This tells the build system to build the LLVM profiler runtime.
# Without it, the compiler can't produce coverage-instrumented binaries,
# and many of the coverage tests will be skipped.
build.profiler = true

# Enable debug assertions in the compiler.
rust.debug-assertions = true
```

Source: [`llvm-coverage-instrumentation`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/llvm-coverage-instrumentation.md#recommended-bootstraptoml-settings).
