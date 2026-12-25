# High-level overview of the compiler source: workspace structure

## High-level overview of the compiler source

Now that we have [seen what the compiler does](overview-of-the-compiler/invocation-lexing-and-parsing.md),
let's take a look at the structure of the [`rust-lang/rust`](https://github.com/rust-lang/rust) repository,
where the rustc source code lives.

> You may find it helpful to read the ["Overview of the compiler"](overview-of-the-compiler/invocation-lexing-and-parsing.md)
> chapter, which introduces how the compiler works, before this one.

## Workspace structure

The [`rust-lang/rust`](https://github.com/rust-lang/rust) repository consists of a single large cargo workspace
containing the compiler, the standard libraries ([`core`](https://github.com/rust-lang/rust/tree/HEAD/library/core), [`alloc`](https://github.com/rust-lang/rust/tree/HEAD/library/alloc), [`std`](https://github.com/rust-lang/rust/tree/HEAD/library/std),
[`proc_macro`](https://github.com/rust-lang/rust/tree/HEAD/library/proc_macro), [`etc`](https://github.com/rust-lang/rust/tree/HEAD/src/etc)), and [`rustdoc`](https://github.com/rust-lang/rust/tree/HEAD/src/tools/rustdoc), along with the build system and a
bunch of tools and submodules for building a full Rust distribution.

The repository consists of three main directories:

- [`compiler/`](https://github.com/rust-lang/rust/tree/HEAD/compiler) contains the source code for `rustc`. It consists of many crates
  that together make up the compiler.
  
- [`library/`](https://github.com/rust-lang/rust/tree/HEAD/library) contains the standard libraries ([`core`](https://github.com/rust-lang/rust/tree/HEAD/library/core), [`alloc`](https://github.com/rust-lang/rust/tree/HEAD/library/alloc), [`std`](https://github.com/rust-lang/rust/tree/HEAD/library/std),
  [`proc_macro`](https://github.com/rust-lang/rust/tree/HEAD/library/proc_macro), [`test`](https://github.com/rust-lang/rust/tree/HEAD/library/test)), as well as the Rust runtime ([`backtrace`](https://github.com/rust-lang/backtrace-rs/), [`rtstartup`](https://github.com/rust-lang/rust/tree/HEAD/library/rtstartup),
  [`lang_start`](https://github.com/rust-lang/rust/blob/HEAD/library/std/src/rt.rs)).
  
- [`tests/`](https://github.com/rust-lang/rust/tree/HEAD/tests) contains the compiler tests.
  
- [`src/`](https://github.com/rust-lang/rust/tree/HEAD/src) contains the source code for [`rustdoc`](https://github.com/rust-lang/rust/tree/HEAD/src/tools/rustdoc), [`clippy`](https://github.com/rust-lang/rust/tree/HEAD/src/tools/clippy), [`cargo`](https://github.com/rust-lang/cargo), the build system,
  language docs, etc.

## rustdoc

The bulk of [`rustdoc`](https://github.com/rust-lang/rust/tree/HEAD/src/tools/rustdoc) is in [`librustdoc`](https://doc.rust-lang.org/nightly/nightly-rustc/rustdoc/index.html). However, the [`rustdoc`](https://github.com/rust-lang/rust/tree/HEAD/src/tools/rustdoc) binary
itself is [`src/tools/rustdoc`](https://github.com/rust-lang/rust/tree/HEAD/src/tools/rustdoc), which does nothing except call [`rustdoc::main`](https://doc.rust-lang.org/nightly/nightly-rustc/rustdoc/fn.main.html).

There is also `JavaScript` and `CSS` for the docs in [`src/tools/rustdoc-js`](https://github.com/rust-lang/rust/tree/HEAD/src/tools/rustdoc-js)
and [`src/tools/rustdoc-themes`](https://github.com/rust-lang/rust/tree/HEAD/src/tools/rustdoc-themes). The type definitions for `--output-format=json`
are in a separate crate in [`src/rustdoc-json-types`](https://github.com/rust-lang/rust/tree/HEAD/src/rustdoc-json-types).

You can read more about [`rustdoc`](https://github.com/rust-lang/rust/tree/HEAD/src/tools/rustdoc) in [this chapter](../building-and-debugging-rustc/rustdoc-development/rustdoc-overview.md).

## Tests

The test suite for all of the above is in [`tests/`](https://github.com/rust-lang/rust/tree/HEAD/tests). You can read more
about the test suite [in this chapter](../building-and-debugging-rustc/testing-the-compiler/kinds-of-tests.md).

The test harness is in [`src/tools/compiletest/`](https://github.com/rust-lang/rust/tree/HEAD/src/tools/compiletest).

## Build System

There are a number of tools in the repository just for building the compiler,
standard library, [`rustdoc`](https://github.com/rust-lang/rust/tree/HEAD/src/tools/rustdoc), etc, along with testing, building a full Rust
distribution, etc.

One of the primary tools is [`src/bootstrap/`](https://github.com/rust-lang/rust/tree/HEAD/src/bootstrap). You can read more about
bootstrapping [in this chapter](../bootstrapping/why-rust-compiles-itself.md). The process may also use other tools
from [`src/tools/`](https://github.com/rust-lang/rust/tree/HEAD/src/tools), such as [`tidy/`](https://github.com/rust-lang/rust/tree/HEAD/src/tools/tidy) or [`compiletest/`](https://github.com/rust-lang/rust/tree/HEAD/src/tools/compiletest).

## Standard library

This code is fairly similar to most other Rust crates except that it must be
built in a special way because it can use unstable ([`nightly`](https://doc.rust-lang.org/nightly/nightly-rustc/)) features.
The standard library is sometimes referred to as [`libstd or the "standard facade"`](https://rust-lang.github.io/rfcs/0040-libstd-facade.html).

## Other

There are a lot of other things in the `rust-lang/rust` repo that are related
to building a full Rust distribution. Most of the time you don't need to worry about them.

These include:

- [`src/ci`](https://github.com/rust-lang/rust/tree/HEAD/src/ci): The CI configuration. This actually quite extensive because we
  run a lot of tests on a lot of platforms.
- [`src/doc`](https://github.com/rust-lang/rust/tree/HEAD/src/doc): Various documentation, including submodules for a few books.
- [`src/etc`](https://github.com/rust-lang/rust/tree/HEAD/src/etc): Miscellaneous utilities.
- And more...

Source: [`compiler-src`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/compiler-src.md).
