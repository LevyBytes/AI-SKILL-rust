# Environment variables Cargo sets for 3rd party subcommands

Cargo exposes this environment variable to 3rd party subcommands
(ie. programs named `cargo-foobar` placed in `$PATH`):

* `CARGO` --- Path to the `cargo` binary performing the build.
* `CARGO_MAKEFLAGS` --- Contains parameters needed for Cargo's [jobserver](https://www.gnu.org/software/make/manual/html_node/Job-Slots.html)
  implementation to parallelize subprocesses.
  This is set only when Cargo detects the existence of a jobserver.

For extended information about your environment you may run `cargo metadata`.

Source: [`environment-variables`](https://doc.rust-lang.org/1.100.1/cargo/reference/environment-variables.html#environment-variables-cargo-sets-for-3rd-party-subcommands).
