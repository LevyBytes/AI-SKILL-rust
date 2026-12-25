# Profiling with perf: initial steps, `perf record` and NLL data

## Profiling with perf

This is a guide for how to profile rustc with [perf](https://perf.wiki.kernel.org/index.php/Main_Page).

## Initial steps

- Get a clean checkout of rust-lang/rust
- Set the following settings in your `bootstrap.toml`:
  - `rust.debuginfo-level = 1` - enables line debuginfo
  - leave `build.allocator` unset - lets you do memory use profiling with valgrind
  - leave everything else the defaults
- Run `./x build` to get a full build
- Make a rustup toolchain pointing to that result
  - see [the "build and run" section for instructions](../how-to-build-and-run-the-compiler/download-rustc-and-library-tests.md)

## Gathering a perf profile

perf is an excellent tool on Linux that can be used to gather and analyze all kinds of information.
It is mostly used to figure out where a program spends its time.
It can also be used for other sorts of events, though, like cache misses and so forth.

## The basics

The basic `perf` command is this:

```bash
perf record -F99 --call-graph dwarf XXX
```

The `-F99` tells perf to sample at 99 Hz, which avoids generating too much data for longer runs.

> 99 Hz is often chosen because it is unlikely to be in lockstep with other periodic activity.

The `--call-graph dwarf` tells perf to get call-graph information from debuginfo, which is accurate.
The `XXX` is the command you want to profile.
So, for example, you might do:

```bash
perf record -F99 --call-graph dwarf cargo +<toolchain> rustc
```

to run `cargo` -- here `<toolchain>` should be the name of the toolchain you made in the beginning.
But there are some things to be aware of:

- You probably don't want to profile the time spent building dependencies.
  So something like `cargo build; cargo clean --package $crate` may be helpful
  - Though usually I just do `touch src/lib.rs` and rebuild instead =)
- You probably don't want incremental messing about with your profile.
  So something like `CARGO_INCREMENTAL=0` can be helpful.

In case to avoid the issue of `addr2line xxx/elf: could not read first record` when reading
collected data from `cargo`, you may need use the latest version of `addr2line`:

```bash
cargo install --locked addr2line --features="bin"
```

## Gathering NLL data

If you want to profile an NLL run, you can just pass extra options to
the `cargo rustc` command, like so:

```bash
touch src/lib.rs
CARGO_INCREMENTAL=0 perf record -F99 --call-graph dwarf cargo rustc --profile check --lib -- -Z borrowck=mir
```

Source: [`with-perf`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/profiling/with-perf.md).
