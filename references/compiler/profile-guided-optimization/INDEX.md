# Profile-guided Optimization

- Open when deciding whether PGO is worth it and whether to collect profiles with an instrumented binary or with `perf`. [What is profile-guided optimization, and how instrumentation and sampling differ](what-it-does-and-which-method-to-choose.md).
- Open when running the steps `-Cprofile-generate`, `llvm-profdata merge` and `-Cprofile-use`, or when functions lack profile data. [Profiling with instrumentation, and troubleshooting](profiling-with-instrumentation.md).
- Open when a Cargo project needs the shell commands that build, run, merge and rebuild through `RUSTFLAGS`. [A complete Cargo workflow for profile-guided optimization](cargo-workflow.md).
- Open when starting the sampling cycle: the debug information a build needs, and `perf record -b`. [Profiling with Sampling: building with line tables and collecting samples with Linux `perf`](building-for-sampling-and-collecting-with-perf.md).
- Open when turning `perf` or SEP data into a profile with `llvm-profgen` or `create_llvm_prof` and passing it to `-Cprofile-sample-use`. [Profiling with Sampling: collecting with Intel SEP, converting samples and using the profile](collecting-with-sep-converting-and-using-samples.md).
- Open when one command should replace the manual instrumentation steps. [Community maintained tools: `cargo-pgo`](cargo-pgo.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
