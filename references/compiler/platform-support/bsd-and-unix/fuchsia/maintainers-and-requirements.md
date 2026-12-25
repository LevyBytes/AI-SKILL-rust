# Fuchsia: `aarch64-unknown-fuchsia` and `x86_64-unknown-fuchsia`, maintainers, requirements and walkthrough structure

## `aarch64-unknown-fuchsia` and `x86_64-unknown-fuchsia`

**Tier: 2**

[Fuchsia](https://fuchsia.dev/) is a modern open source operating system that's simple, secure,
updatable, and performant.

## Target maintainers

- [@Nashenas88](https://github.com/Nashenas88)
- [@PiJoules](https://github.com/PiJoules)
- [@erickt](https://github.com/erickt)
- [@ilovepi](https://github.com/ilovepi)
- [@petrhosek](https://github.com/petrhosek)

The up-to-date list can be also found via the
[fuchsia marker team](https://github.com/rust-lang/team/blob/master/teams/fuchsia.toml).

## Table of contents

1. [Requirements](#requirements)
1. [Walkthrough structure](#walkthrough-structure)
1. [Compiling a Rust binary targeting Fuchsia](installing-targets-and-creating-a-cargo-project.md#compiling-a-rust-binary-targeting-fuchsia)
    1. [Targeting Fuchsia with rustup and cargo](installing-targets-and-creating-a-cargo-project.md#targeting-fuchsia-with-rustup-and-cargo)
    1. [Targeting Fuchsia with a compiler built from source](configuring-a-source-build-of-rustc.md)
1. [Creating a Fuchsia package](package-manifests.md)
    1. [Creating a Fuchsia component](component-manifest.md)
    1. [Building a Fuchsia package](building-and-publishing-the-package.md#building-a-fuchsia-package)
1. [Publishing a Fuchsia package](building-and-publishing-the-package.md#publishing-a-fuchsia-package)
    1. [Creating a Fuchsia package repository](building-and-publishing-the-package.md#creating-a-fuchsia-package-repository)
    1. [Publishing Fuchsia package to repository](building-and-publishing-the-package.md#publishing-fuchsia-package-to-repository)
1. [Running a Fuchsia component on an emulator](running-on-an-emulator.md)
    1. [Starting the Fuchsia emulator](running-on-an-emulator.md#starting-the-fuchsia-emulator)
    1. [Watching emulator logs](running-on-an-emulator.md#watching-emulator-logs)
    1. [Serving a Fuchsia package](running-on-an-emulator.md#serving-a-fuchsia-package)
    1. [Running a Fuchsia component](running-on-an-emulator.md#running-a-fuchsia-component)
1. [`.gitignore` extensions](building-and-publishing-the-package.md#gitignore-extensions)
1. [Testing](unit-tests.md)
    1. [Running unit tests](unit-tests.md)
    1. [Running the compiler test suite](compiler-test-suite.md)
1. [Debugging](attaching-zxdb-and-source-paths.md)
    1. [`zxdb`](attaching-zxdb-and-source-paths.md#zxdb)
    1. [Attaching `zxdb`](attaching-zxdb-and-source-paths.md#attaching-zxdb)
    1. [Using `zxdb`](using-zxdb.md)
    1. [Displaying source code in `zxdb`](attaching-zxdb-and-source-paths.md#displaying-source-code-in-zxdb)

## Requirements

This target is cross-compiled from a host environment. You will need a recent
copy of the [Fuchsia SDK](https://chrome-infra-packages.appspot.com/p/fuchsia/sdk/core), which provides the tools, libraries, and binaries
required to build and link programs for Fuchsia.

Development may also be done from the [source tree](https://fuchsia.dev/fuchsia-src/get-started/learn/build).

Fuchsia targets support `std` and follow the `sysv64` calling convention on
x86_64. Fuchsia binaries use the ELF file format.

## Walkthrough structure

This walkthrough will cover:

1. Compiling a Rust binary targeting Fuchsia.
1. Building a Fuchsia package.
1. Publishing and running a Fuchsia package to a Fuchsia emulator.

For the purposes of this walkthrough, we will only target `x86_64-unknown-fuchsia`.

Source: [`fuchsia`](https://doc.rust-lang.org/1.100.1/rustc/platform-support/fuchsia.html).
