# Unstable Cargo rebuild detection: `-Z checksum-freshness`, `-Z binary-dep-depinfo` and `-Z mtime-on-use`

## checksum-freshness

* Tracking issue: [#14136](https://github.com/rust-lang/cargo/issues/14136)

The `-Z checksum-freshness` flag will replace the use of file mtimes in cargo's
fingerprints with a file checksum value. This is most useful on systems with a poor
mtime implementation, or in CI/CD. The checksum algorithm can change without notice
between cargo versions. Fingerprints are used by cargo to determine when a crate needs to be rebuilt.

For the time being files ingested by build script will continue to use mtimes, even when `checksum-freshness`
is enabled. This is not intended as a long term solution.

```toml
# .cargo/config.toml
[unstable]
checksum-freshness = true

[build]
fingerprint = "content"
```

### `build.fingerprint`

* Type: string
* Default: `"mtime"`
* Environment: `CARGO_BUILD_FINGERPRINT`

Select the method used for detecting when a build should occur based on source input changes.

* `mtime`: Last modified time of the input
* `content`: Checksum of the input

> [!NOTE]
> This does not affect the build script `cargo::rerun-if-changed` directive.

## binary-dep-depinfo

* Tracking rustc issue: [#63012](https://github.com/rust-lang/rust/issues/63012)

The `-Z binary-dep-depinfo` flag causes Cargo to forward the same flag to
`rustc` which will then cause `rustc` to include the paths of all binary
dependencies in the "dep info" file (with the `.d` extension). Cargo then uses
that information for change-detection (if any binary dependency changes, then
the crate will be rebuilt). The primary use case is for building the compiler
itself, which has implicit dependencies on the standard library that would
otherwise be untracked for change-detection.

## mtime-on-use

* Original Issue: [#6477](https://github.com/rust-lang/cargo/pull/6477)
* Cache usage meta tracking issue: [#7150](https://github.com/rust-lang/cargo/issues/7150)

The `-Z mtime-on-use` flag is an experiment to have Cargo update the mtime of
used files to make it easier for tools like cargo-sweep to detect which files
are stale. For many workflows this needs to be set on *all* invocations of cargo.
To make this more practical setting the `unstable.mtime_on_use` flag in `.cargo/config.toml`
or the corresponding ENV variable will apply the `-Z mtime-on-use` to all
invocations of nightly cargo. (the config flag is ignored by stable)

Source: [`unstable`](https://doc.rust-lang.org/1.100.1/cargo/reference/unstable.html#checksum-freshness).
