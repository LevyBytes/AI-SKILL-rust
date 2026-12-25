# Unstable compiler flags: dumping, printing, profiling and diagnostics

A feature without a tracking issue is likely internal to the compiler, not being intended for general use.

| Flag | What it does | Tracking issue |
| --- | --- | --- |
| `-Z check-cfg-all-expected` | show all expected values in check-cfg diagnostics (default: no) | none |
| `-Z deduplicate-diagnostics` | deduplicate identical diagnostics (default: yes) | none |
| `-Z dump-dep-graph` | dump the dependency graph to `$RUST_DEP_GRAPH` as both a text file and a GraphViz dot file (default: ./dep\_graph.{dot, txt}) (default: no) | none |
| `-Z dump-mir` | dump MIR state to file. `val` is used to select which passes and functions to dump. For example: `all` matches all passes and functions, `foo` matches all passes for functions whose name contains 'foo', `foo & ConstProp` only the 'ConstProp' pass for function names containing 'foo', `foo \| bar` all passes for function names containing 'foo' or 'bar'. | none |
| `-Z dump-mir-dataflow` | in addition to `.mir` files, create graphviz `.dot` files with dataflow results (default: no) | none |
| `-Z dump-mir-dir` | the directory the MIR is dumped into (default: `mir_dump`) | none |
| `-Z dump-mir-exclude-alloc-bytes` | exclude the raw bytes of allocations when dumping MIR (used in tests) (default: no) | none |
| `-Z dump-mir-exclude-pass-number` | exclude the pass number when dumping MIR (used in tests) (default: no) | none |
| `-Z dump-mir-graphviz` | in addition to `.mir` files, create graphviz `.dot` files (default: no) | none |
| `-Z fewer-names` | reduce memory use by retaining fewer names within compilation artifacts (LLVM-IR) (default: no) | none |
| `-Z graphviz-dark-mode` | use dark-themed colors in graphviz output (default: no) | none |
| `-Z graphviz-font` | use the given `fontname` in graphviz output; can be overridden by setting environment variable `RUSTC_GRAPHVIZ_FONT` (default: `Courier, monospace`) | none |
| `-Z help` | Print unstable compiler options | none |
| `-Z human-readable-cgu-names` | generate human-readable, predictable names for codegen units (default: no) | none |
| `-Z identify-regions` | display unnamed regions as `'<id>`, using a non-ident unique id (default: no) | none |
| `-Z ignore-directory-in-diagnostics-source-blocks` | do not display the source code block in diagnostics for files in the directory | none |
| `-Z incremental-ignore-spans` | ignore spans during ICH computation -- used for testing (default: no) | none |
| `-Z input-stats` | print some statistics about AST and HIR (default: no) | none |
| `-Z llvm-time-trace` | generate JSON tracing data file from LLVM data (default: no) | none |
| `-Z macro-backtrace` | show macro backtraces (default: no) | none |
| `-Z meta-stats` | gather metadata statistics (default: no) | none |
| `-Z metrics-dir` | the directory metrics emitted by rustc are dumped into (implicitly enables default set of metrics) | none |
| `-Z mir-include-spans` | include extra comments in mir pretty printing, like line numbers and statement indices, details about types, etc. (boolean for all passes, 'nll' to enable in NLL MIR only, default: 'nll') | none |
| `-Z no-profiler-runtime` | prevent automatic injection of the profiler\_builtins crate | none |
| `-Z print-codegen-stats` | print codegen statistics (default: no) | none |
| `-Z print-codegen-stats-json` | print codegen statistics in JSON to a file (default: no) | none |
| `-Z print-llvm-passes` | print the LLVM optimization passes being run (default: no) | none |
| `-Z print-mono-items` | print the result of the monomorphization collection pass (default: no) | none |
| `-Z print-type-sizes` | print layout information for each type encountered (default: no) | none |
| `-Z proc-macro-backtrace` | show backtraces for panics during proc-macro execution (default: no) | none |
| `-Z profile-closures` | profile size of closures | none |
| `-Z profiler-runtime` | name of the profiler runtime crate to automatically inject (default: `profiler_builtins`) | none |
| `-Z remark-dir` | directory into which to write optimization remarks (if not specified, they will be written to standard error output) | none |
| `-Z sanitizer-cfi-diag` | enable CFI diagnostics (default: no) | none |
| `-Z self-profile-counter` | counter used by the self profiler (default: `wall-time`), one of: `wall-time` (monotonic clock, i.e. `std::time::Instant`) `instructions:u` (retired instructions, userspace-only) `instructions-minus-irqs:u` (subtracting hardware interrupt counts for extra accuracy) | none |
| `-Z span-debug` | forward proc\_macro::Span's `Debug` impl to `Span` | none |
| `-Z span-free-formats` | exclude spans when debug-printing compiler state (default: no) | none |
| `-Z teach` | show extended diagnostic help (default: no) | none |
| `-Z time-llvm-passes` | measure time of each LLVM pass (default: no) | none |
| `-Z time-passes` | measure time of each rustc pass (default: no) | none |
| `-Z time-passes-format` | the format to use for -Z time-passes (`text` (default) or `json`) | none |
| `-Z trace-macros` | for every macro invocation, print its name and arguments (default: no) | none |
| `-Z trim-diagnostic-paths` | in diagnostics, use heuristics to shorten paths referring to items | none |
| `-Z ui-testing` | emit compiler diagnostics in a form suitable for UI testing (default: no) | none |
| `-Z unpretty` | present the input source, unstable (and less-pretty) variants; `normal`, `expanded`, `expanded,identified`, `expanded,hygiene` (with internal representations), `ast-tree` (raw AST before expansion), `ast-tree,expanded` (raw AST after expansion), `hir` (the HIR), `hir,identified`, `hir,typed` (HIR with types for each node), `hir-tree` (dump the raw HIR), `thir-tree`, `thir-flat`, `mir` (the MIR), or `mir-cfg` (graphviz formatted MIR) | none |
| `-Z verbose-internals` | in general, enable more debug printouts (default: no) | none |
| `-Z write-long-types-to-disk` | whether long type names should be written to files instead of being printed in errors | none |

Source: [The Rust Unstable Book](https://doc.rust-lang.org/1.100.1/unstable-book/compiler-flags.html), generated from source.
