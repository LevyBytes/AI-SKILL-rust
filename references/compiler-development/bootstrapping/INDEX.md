# Bootstrapping

- Open when asking where the first `rustc` came from and why the current beta is downloaded for a build. [Bootstrapping the compiler: an older compiler builds the newer one](why-rust-compiles-itself.md).
- Open when asking which compiler and `std` build which, what gets distributed, or why stage 2 is needed. [Stages of bootstrapping: stage 0, 1, 2 and 3](stages-zero-to-three.md).
- Open when asking which `--stage` applies when `./x build`, `test`, `dist` or `install` is given none. [Building the stages: the default stage of each `x` command](default-stage-of-each-x-command.md).
- Open when working out what `--stage N` means in a certain `./x` command, with right and wrong examples. [Understanding stages of bootstrap: artifacts, uplifting, building and running](stage-flags-and-artifacts.md).
- Open when a build has two standard libraries in play, `--keep-stage` seems unsafe or `std` is rebuilt for a target. [Stages and `std`: which library each compiler links and uses, also when cross-compiling](stages-and-std.md).
- Open when compiler source uses a feature that the beta compiler treats differently or does not have yet. [Complications of bootstrapping: `--cfg bootstrap` and `RUSTC_BOOTSTRAP`](cfg-bootstrap-and-rustc-bootstrap.md).
- Open when asking where a compiler loads `std`, `proc_macro` or `rustc_private` crates from. [What is a 'sysroot'? Its directories and `-Z force-unstable-if-unmarked`](what-is-a-sysroot.md).
- Open when `RUSTFLAGS_BOOTSTRAP`, `CARGOFLAGS` or `--test-args` should reach one stage, or `RUSTC_STAGE was not set` appears. [Passing flags to commands invoked by `bootstrap`, and its environment variables](flags-and-environment-variables.md).
- Open when a line such as `Building stage0 library artifacts` or `Assembling stage1 compiler` is unclear. [Clarification of build command's `stdout`](reading-build-output.md).
- Open when adding or tracing a build action in `src/bootstrap`. [How Bootstrap does it: `Step`, `Builder::ensure` and the entry points](how-bootstrap-does-it.md).
- Open when a new in-tree program must be built by the right compiler stage. [Writing tools in Bootstrap: `Mode::ToolBootstrap`, `ToolStd` and `ToolRustcPrivate`](writing-tools-in-bootstrap.md).
- Open when an external crate such as `compiler-builtins` and the compiler each need the other's new version first. [`cfg(bootstrap)` in compiler dependencies](cfg-bootstrap-in-dependencies.md).
- Open when the Cargo and `rustc` commands that a build executes should be printed. [Debugging bootstrap: `println` logging with `-v` and `-vv`](verbose-output-for-debugging.md).
- Open when the order and duration of executed steps should be logged or viewed as a Chrome trace. [`tracing` in bootstrap: enabling output with `BOOTSTRAP_TRACING`](tracing-output-of-bootstrap.md).
- Open when instrumenting a `Step` with events or spans behind the optional feature. [Using `tracing` in bootstrap code, and rust-analyzer integration](adding-tracing-calls-to-bootstrap.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
