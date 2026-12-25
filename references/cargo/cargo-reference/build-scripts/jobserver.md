# Jobserver: sharing Cargo's parallel job limit with a build script

Cargo and `rustc` use the [jobserver protocol](http://make.mad-scientist.net/papers/jobserver-implementation/), developed for GNU make, to
coordinate concurrency across processes. It is essentially a semaphore that
controls the number of jobs running concurrently. The concurrency may be set
with the `--jobs` flag, which defaults to the number of logical CPUs.

Each build script inherits one job slot from Cargo, and should endeavor to
only use one CPU while it runs. If the script wants to use more CPUs in
parallel, it should use the [`jobserver` crate](https://crates.io/crates/jobserver) to coordinate with Cargo.

As an example, the [`cc` crate](https://crates.io/crates/cc) may enable the optional `parallel` feature
which will use the jobserver protocol to attempt to build multiple C files
at the same time.

Source: [`build-scripts`](https://doc.rust-lang.org/1.100.1/cargo/reference/build-scripts.html#jobserver).
