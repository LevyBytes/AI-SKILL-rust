# Debugging the compiler

- Open when looking for unstable options such as `-Z verbose-internals` or for advice on queries, LLVM or the borrow checker. [Debugging the compiler: `-Z` flags and other debugging chapters](z-flags-and-other-debugging-chapters.md).
- Open when a debugger or backtrace shows no symbols because `rustc` was built without debug information. [Configuring the compiler for debugging: `rust.debug` and `debuginfo-level`](debug-options-in-bootstrap-toml.md).
- Open when the compiler panics and `RUST_BACKTRACE=1` or `RUSTC_ICE=0` should control what it leaves behind. [Getting a backtrace of an ICE and suppressing the ICE file](ice-backtrace-and-ice-file.md).
- Open when asking which compiler code emits an ordinary error message or a bug hidden until the end. [Getting a backtrace for errors and delayed bugs: `-Z treat-err-as-bug`](backtrace-of-an-error-or-delayed-bug.md).
- Open when only the source line that created a diagnostic is wanted, without a full backtrace. [Getting the error creation location with `-Z track-diagnostics`](error-creation-location.md).
- Open when finding the pull request that changed `rustc` behavior, or installing the compiler built for one commit. [Narrowing (bisecting) regressions and downloading artifacts from CI](bisecting-regressions-and-ci-artifacts.md).
- Open when dumping generics, variances, hidden types or other internal facts of an item, or viewing a `.dot` graph. [`#[rustc_*]` TEST attributes and Graphviz output](rustc-dump-attributes.md).
- Open when the `Layout` that the compiler computed for a type should be printed. [Dumping type layouts with `#[rustc_dump_layout]`](dumping-type-layouts.md).
- Open when stepping through a stage 1 compiler in Visual Studio Code with a `launch.json`. [Configuring CodeLLDB for debugging `rustc`](codelldb-in-vscode.md).
- Open when compiler log output is wanted, or `debug!` and `trace!` calls print nothing. [Using tracing to debug the compiler: `RUSTC_LOG`, its companions and `debug-logging`](rustc-log-and-its-variables.md).
- Open when logging only calls to one `#[instrument]` function, narrowed by crate or argument value. [Function level filters for `RUSTC_LOG`](function-level-log-filters.md).
- Open when logging everything that happens while one query, such as `typeck`, runs for a certain key. [Query level filters for `RUSTC_LOG`](query-level-log-filters.md).
- Open when logging a whole compiler module or crate at `debug` or `info` level, also in `rustdoc`. [Broad module level filters for `RUSTC_LOG`](module-level-log-filters.md).
- Open when compiler log output loses its ANSI highlighting when piped to `less`. [Log colors: `RUSTC_LOG_COLOR` and pagers](log-colors.md).
- Open when adding tracing calls to compiler code and deciding which to leave in the commit. [Logging etiquette and conventions for `debug!` and `#[instrument]`](logging-etiquette-and-conventions.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
