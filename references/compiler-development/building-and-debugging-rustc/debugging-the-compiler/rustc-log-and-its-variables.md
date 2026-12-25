# Using tracing to debug the compiler: `RUSTC_LOG`, its companions and `debug-logging`

## Getting logging output

The compiler uses the [`tracing`](https://docs.rs/tracing) crate for logging.

For details, see the chapter on tracing.

## Using tracing to debug the compiler

The compiler has a lot of [`debug!`](https://docs.rs/tracing/0.1/tracing/macro.debug.html) (or `trace!`) calls, which print out logging information
at many points.
These are very useful to at least narrow down the location of
a bug if not to find it entirely, or just to orient yourself as to why the
compiler is doing a particular thing.

To see the logs, you need to set the `RUSTC_LOG` environment variable to your log filter.
The full syntax of the log filters can be found in the [rustdoc
of `tracing-subscriber`](https://docs.rs/tracing-subscriber/0.2.24/tracing_subscriber/filter/struct.EnvFilter.html#directives).

## Environment variables

This is an overview of the environment variables rustc accepts to customize its tracing output.
The definition of these can mostly be found in `compiler/rustc_log/src/lib.rs`.

|  Name                     | Usage                                                                                                                   |
| ------------------------- | ----------------------------------------------------------------------------------------------------------------------- |
| `RUSTC_LOG`               | Tracing filters (see the rest of this page)                                                                             |
| `RUSTC_LOG_COLOR`         | `always`, `never` or `auto`.                                                                                            |
| `RUSTC_LOG_ENTRY_EXIT`    | if set and not '0', log span entry/exit.                                                                                |
| `RUSTC_LOG_THREAD_IDS`    | if set and equal to '1', also log thread ids.                                                                           |
| `RUSTC_LOG_BACKTRACE`     | Capture and print a backtrace if a trace is emitted with a target that matches the provided string value.               |
| `RUSTC_LOG_LINES`         | If `1`, indents log lines based on depth.                                                                               |
| `RUSTC_LOG_FORMAT_JSON`   | If `1`, outputs logs as JSON. The exact parameters can be found in `rustc_log/src/lib.rs` but the format is *UNSTABLE*. |
| `RUSTC_LOG_OUTPUT_TARGET` | If provided, logs go to the provided file name instead of stderr.                                                       |

## How to keep or remove `debug!` and `trace!` calls from the resulting binary

While calls to `error!`, `warn!` and `info!` are included in every build of the compiler,
calls to `debug!` and `trace!` are only included in the program if
`rust.debug-logging=true` is turned on in bootstrap.toml (it is
turned off by default), so if you don't see `DEBUG` logs, especially
if you run the compiler with `RUSTC_LOG=rustc rustc some.rs` and only see
`INFO` logs, make sure that `rust.debug-logging=true` is turned on in your bootstrap.toml.

Source: [`compiler-debugging`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/compiler-debugging.md), [`tracing`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/tracing.md).
