# Profiling the compiler

- Open when deciding between a perf run, `-Z self-profile`, a native profiler and `cargo build --timings`. [Profiling the compiler: which tool to use](choosing-a-profiling-tool.md).
- Open when building the compiler takes too long and generic functions that emit much LLVM IR should be found. [Optimizing rustc's bootstrap times with `cargo-llvm-lines`](llvm-lines-and-bootstrap-times.md).
- Open when sampling a `rustc` run on Linux, from the `bootstrap.toml` settings to the command line. [Profiling with perf: initial steps, `perf record` and NLL data](recording-with-perf.md).
- Open when a benchmark on the performance site regressed and should be profiled by hand on Linux. [Gathering a perf profile from a `perf.rust-lang.org` test](perf-profile-of-a-benchmark.md).
- Open when asking what percentage of samples lies in one function, or in another called from it. [Analyzing a perf profile with `perf focus`: time spent in a function](perf-focus-time-of-a-function.md).
- Open when exploring a hot spot with `--tree-callees` and `--relative`. [`perf focus`: where a function spends its time, and relative percentages](perf-focus-callee-tree.md).
- Open when capturing CPU and memory use of a `rustc` bootstrap into an ETL file. [Profiling on Windows: introducing WPR and WPA, and recording](windows-recording-with-wpr.md).
- Open when reading a recorded ETL file with the prepared rustc profile and its other tabs. [Profiling on Windows: analysis in WPA](windows-analysis-with-wpa.md).
- Open when comparing two local compilers or profiling a benchmark with the suite built into bootstrap. [Profiling with rustc-perf: `./x perf`](rustc-perf-with-x-perf.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
