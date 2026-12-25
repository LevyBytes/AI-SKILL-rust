# Ecosystem testing

- Open when comparing the ways in which rust-lang/rust checks real-world code for regressions. [Ecosystem testing: Crater, `cargotest` and large OSS project builders](testing-methods.md).
- Open when a potentially breaking compiler change needs its impact measured on every crate of crates.io. [Crater: when to run it and how to request a run](crater.md).
- Open when a pull request breaks the Fuchsia builder or should be checked with a bors try job first. [Fuchsia integration tests: CI job, contacts and target support](fuchsia-ci-job.md).
- Open when a regression in the Fuchsia build must be investigated with Docker and a kept source tree. [Building Fuchsia locally and modifying the checkout](building-fuchsia-locally.md).
- Open when naming a Fuchsia build target, adding `rustc` flags or repeating a single failing command. [Customizing the Fuchsia build: GN targets, flags and ninja](customizing-the-fuchsia-build.md).
- Open when a compiler change breaks the kernel build in CI and the job must be fixed, disabled or given a new commit hash. [Rust for Linux integration tests](rust-for-linux.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
