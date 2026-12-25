# Glossary: target and test targets

## Target

The meaning of the term *target* depends on the context:

- **Cargo Target** --- Cargo [*packages*](package-project-workspace-and-member.md#package) consist of *targets* which
  correspond to [*artifacts*](crate-module-and-artifact.md#artifact) that will be produced. Packages can
  have library, binary, example, test, and benchmark targets. The
  [list of targets](../cargo-reference/the-manifest-format/cargo-targets/target-tables-name-path-and-edition.md) are configured in the `Cargo.toml`
  [*manifest*](manifest-and-lock-file.md#manifest), often inferred automatically by the [directory
  layout](../cargo-guide/package-layout.md) of the source files.
- **Target Directory** --- Cargo places built artifacts in the *target* directory.
  By default this is a directory named `target` at the [*workspace*](package-project-workspace-and-member.md#workspace) root,
  or the package root if not using a workspace. The directory may be changed with
  the `--target-dir` command-line option, the `CARGO_TARGET_DIR` [environment variable](../cargo-reference/environment-variables/variables-cargo-reads.md),
  or the `build.target-dir` [config option](../cargo-reference/configuration/config-files-and-precedence.md).
  For more information see the [build cache](../cargo-reference/build-cache.md) documentation.
- **Target Architecture** --- The OS and machine architecture for the built
  artifacts are typically referred to as a *target*.
- **Target Tuple** --- A tuple is a specific format for specifying a target
  architecture. Tuples may be referred to as a *target tuple* which is the
  architecture for the artifact produced, and the *host tuple* which is the
  architecture that the compiler is running on. The target tuple can be
  specified with the `--target` command-line option or the `build.target`
  [config option](../cargo-reference/configuration/config-files-and-precedence.md). The general format of the tuple is
  `<arch><sub>-<vendor>-<sys>-<abi>` where:

  - `arch` = The base CPU architecture, for example `x86_64`, `i686`, `arm`,
    `thumb`, `mips`, etc.
  - `sub` = The CPU sub-architecture, for example `arm` has `v7`, `v7s`,
    `v5te`, etc.
  - `vendor` = The vendor, for example `unknown`, `apple`, `pc`, `nvidia`, etc.
  - `sys` = The system name, for example `linux`, `windows`, `darwin`, etc.
    `none` is typically used for bare-metal without an OS.
  - `abi` = The ABI, for example `gnu`, `android`, `eabi`, etc.

  Some parameters may be omitted. Run `rustc --print target-list` for a list of
  supported targets.

## Test Targets

Cargo *test targets* generate binaries which help verify proper operation and
correctness of code. There are two types of test artifacts:

* **Unit test** --- A *unit test* is an executable binary compiled directly from
  a library or a binary target. It contains the entire contents of the library
  or binary code, and runs `#[test]` annotated functions, intended to verify
  individual units of code.
* **Integration test target** --- An [*integration test
  target*](../cargo-reference/the-manifest-format/cargo-targets/tests.md#integration-tests) is an executable binary compiled from a *test
  target* which is a distinct [*crate*](crate-module-and-artifact.md#crate) whose source is located in the
  `tests` directory or specified by the [`[[test]]` table](../cargo-reference/the-manifest-format/cargo-targets/target-tables-name-path-and-edition.md) in the
  `Cargo.toml` [*manifest*](manifest-and-lock-file.md#manifest). It is intended to only test the public
  API of a library, or execute a binary to verify its operation.

Source: [`glossary`](https://doc.rust-lang.org/1.100.1/cargo/appendix/glossary.html#target).
