# Pipes to and from a child process

The `std::process::Child` struct represents a child process, and exposes the
`stdin`, `stdout` and `stderr` handles for interaction with the underlying
process via pipes.

The full example is in [pipes-example.rs](../../../assets/by-example/pipes-example.rs), 45 lines. It is marked `ignore` upstream.

Source: [`pipe`](https://doc.rust-lang.org/1.100.1/rust-by-example/std_misc/process/pipe.html).
