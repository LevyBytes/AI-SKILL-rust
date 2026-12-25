# Controlling when tests are run: `needs-*` directives, codegen backends and LLVM versions

The following directives will check rustc build settings and target settings:

- `needs-asm-support` - ignores if the **host** architecture doesn't have
  stable support for `asm!`.
  For tests that cross-compile to explicit targets
  via `--target`, use `needs-llvm-components` instead to ensure the appropriate
  backend is available.
- `needs-asm-ret` - ignores if the target does not have a `ret` instruction
  in its assembly syntax.
  Most target architectures have this instruction,
  making it handy for portable inline-assembly tests, but some architectures
  (e.g. 32-bit ARM) do not have it.
- `needs-profiler-runtime` - ignores the test if the profiler runtime was not
  enabled for the target (`build.profiler = true` in `bootstrap.toml`)
- `needs-sanitizer-support` - ignores if the sanitizer support was not enabled
  for the target (`build.sanitizers = true` in `bootstrap.toml`)
- `needs-sanitizer-{address,hwaddress,leak,memory,thread}` - ignores if the
  corresponding sanitizer is not enabled for the target (AddressSanitizer,
  hardware-assisted AddressSanitizer, LeakSanitizer, MemorySanitizer or
  ThreadSanitizer respectively)
- `needs-run-enabled` - ignores if it is a test that gets executed, and running
  has been disabled.
  Running tests can be disabled with the `x test --run=never` flag, or running on fuchsia.
- `needs-unwind` - ignores if the target does not support unwinding
- `needs-rust-lld` - ignores if the rust lld support is not enabled (`rust.lld = true` in `bootstrap.toml`)
- `needs-threads` - ignores if the target does not have threading support
- `needs-subprocess` - ignores if the target does not have subprocess support
- `needs-symlink` - ignores if the target does not support symlinks.
  This can be the case on Windows if the developer did not enable privileged symlink permissions.
- `ignore-std-debug-assertions` - ignores if std was built with debug assertions.
- `needs-std-debug-assertions` - ignores if std was not built with debug assertions.
- `ignore-std-remap-debuginfo` - ignores if std was built with remapping of it's sources.
- `needs-std-remap-debugino` - ignores if std was not built with remapping of it's sources.
- `ignore-rustc-debug-assertions` - ignores if rustc was built with debug assertions.
- `needs-rustc-debug-assertions` - ignores if rustc was not built with debug assertions.
- `needs-target-has-atomic` - ignores if target does not have support for all
  specified atomic widths, e.g. the test with `//@ needs-target-has-atomic: 8, 16, ptr` will only run if it supports the comma-separated list of atomic widths.
- `needs-dynamic-linking` - ignores if target does not support dynamic linking
  (which is orthogonal to it being unable to create `dylib` and `cdylib` crate types)
- `needs-crate-type` - ignores if target platform does not support one or more
  of the comma-delimited list of specified crate types.
  For example,
  `//@ needs-crate-type: cdylib, proc-macro` will cause the test to be ignored
  on `wasm32-unknown-unknown` target because the target does not support the
  `proc-macro` crate type.
- `needs-target-std` - ignores if target platform does not have std support.
  - See also [`#![no_std]`/`#![no_core]` and implied `needs-target-std` for
    codegen tests](../codegen-tests.md).
- `ignore-backends` - ignores the listed backends, separated by whitespace characters.
  Please note
  that this directive can be overriden with the `--bypass-ignore-backends=[BACKEND]` command line
  flag.
- `needs-backends` - only runs the test if current codegen backend is listed.
- `needs-offload` - ignores if our LLVM backend was not built with offload support.
- `needs-enzyme` - ignores if our Enzyme submodule was not built.

The following directives will check LLVM support:

- `exact-llvm-major-version: 19` - ignores if the llvm major version does not
  match the specified llvm major version.
- `min-llvm-version: 13.0` - ignored if the LLVM version is less than the given value
- `min-system-llvm-version: 12.0` - ignored if using a system LLVM and its
  version is less than the given value
- `max-llvm-major-version: 19` - ignored if the LLVM major version is higher
  than the given major version
- `ignore-llvm-version: 9.0` - ignores a specific LLVM version
- `ignore-llvm-version: 7.0 - 9.9.9` - ignores LLVM versions in a range (inclusive)
- `needs-llvm-components: powerpc` - ignores if the specific LLVM component was not built.
  Note: The test will fail on CI (when
  `COMPILETEST_REQUIRE_ALL_LLVM_COMPONENTS` is set) if the component does not exist.
- `needs-forced-clang-based-tests` - test is ignored unless the environment
  variable `RUSTBUILD_FORCE_CLANG_BASED_TESTS` is set, which enables building clang alongside LLVM
  - This is only set in two CI jobs ([`test-x86_64-gnu-debug`](https://github.com/rust-lang/rust/blob/32d94cc9be3f6e6c3fa1deaea9e0ab93c4980dba/src/ci/docker/host-x86_64/test-x86_64-gnu-debug/Dockerfile#L32) and
    [`test-aarch64-gnu-debug`](https://github.com/rust-lang/rust/blob/32d94cc9be3f6e6c3fa1deaea9e0ab93c4980dba/src/ci/docker/host-aarch64/test-aarch64-gnu-debug/Dockerfile#L32)), which only runs a subset of `run-make` tests.
    Other tests with this directive will not run at all, which is usually not what you want.

See also [Debuginfo tests](../debuginfo-tests.md) for directives for ignoring debuggers.

Source: [`directives`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/tests/directives.md#controlling-when-tests-are-run).
