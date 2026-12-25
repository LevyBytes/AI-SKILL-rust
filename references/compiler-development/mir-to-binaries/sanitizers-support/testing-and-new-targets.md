# Testing sanitizers and enabling one on a new target

Sanitizers are validated by code generation tests in
[`tests/codegen-llvm/sanitize*.rs`](https://github.com/rust-lang/rust/tree/HEAD/tests/codegen-llvm) and end-to-end functional tests in
[`tests/ui/sanitizer/`](https://github.com/rust-lang/rust/tree/HEAD/tests/ui/sanitizer) directory.

Testing sanitizer functionality requires the sanitizer runtimes (built when
`build.sanitizer = true` in `bootstrap.toml`) and target providing support for particular a sanitizer.
When a sanitizer is unsupported on a given target, sanitizer tests will be ignored.
This behaviour is controlled by compiletest `needs-sanitizer-*` directives.

## Enabling a sanitizer on a new target

To enable a sanitizer on a new target which is already supported by LLVM:

1. Include the sanitizer in the list of `supported_sanitizers` in [the target
   definition](https://github.com/rust-lang/rust/blob/1.55.0/compiler/rustc_target/src/spec/x86_64_unknown_linux_gnu.rs#L10-L11).
   `rustc --target .. -Zsanitizer=..` should now recognize the sanitizer as supported.
2. [Build the runtime for the target and include it in the libdir.](https://github.com/rust-lang/rust/blob/1ead4761e9e2f056385768614c23ffa7acb6a19e/src/bootstrap/src/core/build_steps/llvm.rs#L1073-L1111)
3. [Teach compiletest that your target now supports the sanitizer.](https://github.com/rust-lang/rust/blob/1.55.0/src/tools/compiletest/src/util.rs#L87-L116)
   Tests marked with `needs-sanitizer-*` should now run on the target.
4. Run tests `./x test --force-rerun tests/ui/sanitize/` to verify.
5. [--enable-sanitizers in the CI configuration](https://github.com/rust-lang/rust/blob/1.55.0/src/ci/docker/host-x86_64/dist-x86_64-linux/Dockerfile#L94) to build and
   distribute the sanitizer runtime as part of the release process.

Source: [`sanitizers`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/sanitizers.md#testing-sanitizers).
