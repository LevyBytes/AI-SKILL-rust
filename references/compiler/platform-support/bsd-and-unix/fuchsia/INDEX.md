# Fuchsia: `aarch64-unknown-fuchsia` and `x86_64-unknown-fuchsia`

- Open when starting with the Fuchsia SDK, or finding which step of the walkthrough covers a task. [Fuchsia: `aarch64-unknown-fuchsia` and `x86_64-unknown-fuchsia`, maintainers, requirements and walkthrough structure](maintainers-and-requirements.md).
- Open when choosing between `rustup` and a self-built compiler, or creating the `hello_fuchsia` project of the walkthrough. [Fuchsia: Targeting Fuchsia with rustup and cargo, from installing the targets to `.cargo/config.toml`](installing-targets-and-creating-a-cargo-project.md).
- Open when asking what the `-Lnative` paths into the SDK mean, or where `cargo build` puts the Fuchsia binary. [Fuchsia: building the Cargo project against the SDK](building-the-cargo-project.md).
- Open when writing the `bootstrap.toml`, the install prefix and the `config-env.sh` variables that point `clang` at the SDK. [Fuchsia: Targeting Fuchsia with a compiler built from source, configuration](configuring-a-source-build-of-rustc.md).
- Open when running `x.py install` and then compiling a single file with `--target` and `-Lnative` options. [Fuchsia: installing and using the `rustc` built from source](installing-and-using-the-built-rustc.md).
- Open when writing the package manifest and `meta/package` file, and laying out the `pkg` folder. [Fuchsia: Creating a Fuchsia package](package-manifests.md).
- Open when writing a `.cml` file and compiling it with `cmc`. [Fuchsia: Creating a Fuchsia component](component-manifest.md).
- Open when running `ffx package build` and `ffx repository publish`, or ignoring the generated files in Git. [Fuchsia: Building a Fuchsia package and publishing it to a repository](building-and-publishing-the-package.md).
- Open when starting the emulator, watching its logs, serving the repository and launching the component. [Fuchsia: Running a Fuchsia component on an emulator](running-on-an-emulator.md).
- Open when a crate's `#[test]` functions should run on a Fuchsia device. [Fuchsia: Running unit tests](unit-tests.md).
- Open when testing `rustc` itself with `fuchsia-test-runner.py`. [Fuchsia: Running the compiler test suite](compiler-test-suite.md).
- Open when connecting the debugger to an emulator with symbol paths, or when it shows no library source. [Fuchsia: Debugging: attaching `zxdb` and displaying source code](attaching-zxdb-and-source-paths.md).
- Open when setting breakpoints, launching the component and printing variables in the debugger. [Fuchsia: Using `zxdb`](using-zxdb.md).
- Open when one failing `rustc` test must be stopped and inspected on the device. [Fuchsia: Debugging the compiler test suite](debugging-the-compiler-test-suite.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
