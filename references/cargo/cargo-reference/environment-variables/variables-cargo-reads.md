# Environment variables Cargo reads, such as `CARGO_HOME` and `RUSTFLAGS`

## Environment Variables

Cargo sets and reads a number of environment variables which your code can detect
or override. Here is a list of the variables Cargo sets, organized by when it interacts
with them:

## Environment variables Cargo reads

You can override these environment variables to change Cargo's behavior on your
system:

* `CARGO_LOG` --- Cargo uses the [`tracing`](https://docs.rs/tracing) crate to display debug log messages.
  The `CARGO_LOG` environment variable can be set to enable debug logging,
  with a value such as `trace`, `debug`, or `warn`.
  Usually it is only used during debugging. For more details refer to the
  [Debug logging](https://doc.crates.io/contrib/implementation/debugging.html#logging).
* `CARGO_HOME` --- Cargo maintains a local cache of the registry index and of
  git checkouts of crates. By default these are stored under `$HOME/.cargo`
  (`%USERPROFILE%\.cargo` on Windows), but this variable overrides the
  location of this directory. Once a crate is cached it is not removed by the
  clean command.
  For more details refer to the [guide](../../cargo-guide/cargo-home.md).
* `CARGO_TARGET_DIR` --- Location of where to place all generated artifacts,
  relative to the current working directory. See [`build.target-dir`](../configuration/compiler-settings/build-target-dir-and-build-dir.md#buildtarget-dir) to set
  via config.
* `CARGO` --- If set, Cargo will forward this value instead of setting it
  to its own auto-detected path when it builds crates and when it
  executes build scripts and external subcommands. This value is not
  directly executed by Cargo, and should always point at a command that
  behaves exactly like `cargo`, as that's what users of the variable
  will be expecting.
* `RUSTC` --- Instead of running `rustc`, Cargo will execute this specified
  compiler instead. See [`build.rustc`](../configuration/compiler-settings/build-rustc-wrapper-and-rustdoc.md#buildrustc) to set via config.
* `RUSTC_WRAPPER` --- Instead of simply running `rustc`, Cargo will execute this
  specified wrapper, passing as its command-line arguments the rustc
  invocation, with the first argument being the path to the actual rustc.
  Useful to set up a build cache tool such as `sccache`. See
  [`build.rustc-wrapper`](../configuration/compiler-settings/build-rustc-wrapper-and-rustdoc.md#buildrustc-wrapper) to set via config. Setting this to the empty string
  overwrites the config and resets cargo to not use a wrapper.
* `RUSTC_WORKSPACE_WRAPPER` --- Instead of simply running `rustc`, for workspace members Cargo will
  execute this specified wrapper, passing as its command-line arguments the rustc invocation, with
  the first argument being the path to the actual rustc. When building a single-package project
  without workspaces, that package is considered to be the workspace. It affects the filename hash
  so that artifacts produced by the wrapper are cached separately. See
  [`build.rustc-workspace-wrapper`](../configuration/compiler-settings/build-rustc-wrapper-and-rustdoc.md#buildrustc-workspace-wrapper) to set via config. Setting this to the empty string overwrites
  the config and resets cargo to not use a wrapper for workspace members. If both `RUSTC_WRAPPER`
  and `RUSTC_WORKSPACE_WRAPPER` are set, then they will be nested: the final invocation is
  `$RUSTC_WRAPPER $RUSTC_WORKSPACE_WRAPPER $RUSTC`.
* `RUSTDOC` --- Instead of running `rustdoc`, Cargo will execute this specified
  `rustdoc` instance instead. See [`build.rustdoc`](../configuration/compiler-settings/build-rustc-wrapper-and-rustdoc.md#buildrustdoc) to set via config.
* `RUSTDOCFLAGS` --- A space-separated list of custom flags to pass to all `rustdoc`
  invocations that Cargo performs. In contrast with [`cargo rustdoc`](../../cargo-commands/build-commands/cargo-rustdoc/cargo-rustdoc-description.md), this is
  useful for passing a flag to *all* `rustdoc` instances. See
  [`build.rustdocflags`](../configuration/compiler-settings/build-rustflags-and-rustdocflags.md#buildrustdocflags) for some more ways to set flags. This string is
  split by whitespace; for a more robust encoding of multiple arguments,
  see `CARGO_ENCODED_RUSTDOCFLAGS`.
* `CARGO_ENCODED_RUSTDOCFLAGS` ---  A list of custom flags separated by `0x1f`
  (ASCII Unit Separator) to pass to all `rustdoc` invocations that Cargo performs.
* `RUSTFLAGS` --- A space-separated list of custom flags to pass to all compiler
  invocations that Cargo performs. In contrast with [`cargo rustc`](../../cargo-commands/build-commands/cargo-rustc/cargo-rustc-description.md), this is
  useful for passing a flag to *all* compiler instances. See
  [`build.rustflags`](../configuration/compiler-settings/build-rustflags-and-rustdocflags.md#buildrustflags) for some more ways to set flags. This string is
  split by whitespace; for a more robust encoding of multiple arguments,
  see `CARGO_ENCODED_RUSTFLAGS`.
* `CARGO_ENCODED_RUSTFLAGS` --- A list of custom flags separated by `0x1f`
  (ASCII Unit Separator) to pass to all compiler invocations that Cargo performs.
* `CARGO_INCREMENTAL` --- If this is set to 1 then Cargo will force [incremental
  compilation](../profiles/incremental.md) to be enabled for the current compilation, and when set to 0 it
  will force disabling it. If this env var isn't present then cargo's defaults
  will otherwise be used. See also [`build.incremental`](../configuration/compiler-settings/build-jobs-and-incremental.md#buildincremental) config value.
* `CARGO_CACHE_RUSTC_INFO` --- If this is set to 0 then Cargo will not try to cache
  compiler version information.
* `HTTPS_PROXY` or `https_proxy` or `http_proxy` --- The HTTP proxy to use, see
  [`http.proxy`](../configuration/network-and-registries/http-proxy-and-tls.md#httpproxy) for more detail.
* `HTTP_TIMEOUT` --- The HTTP timeout in seconds, see [`http.timeout`](../configuration/network-and-registries/http-timeouts-and-requests.md#httptimeout) for more
  detail.
* `TERM` --- If this is set to `dumb`, it disables the progress bar.
* `BROWSER` --- The web browser to execute to open documentation with [`cargo doc`](../../cargo-commands/build-commands/cargo-doc/cargo-doc-description.md)'s `--open` flag, see [`doc.browser`](../configuration/doc-browser.md#docbrowser) for more details.
* `RUSTFMT` --- Instead of running `rustfmt`,
  [`cargo fmt`](https://github.com/rust-lang/rustfmt) will execute this specified
  `rustfmt` instance instead.

Source: [`environment-variables`](https://doc.rust-lang.org/1.100.1/cargo/reference/environment-variables.html).
