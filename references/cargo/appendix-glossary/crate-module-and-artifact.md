# Glossary: artifact, crate and module

## Artifact

An *artifact* is the file or set of files created as a result of the
compilation process. This includes linkable libraries, executable binaries,
and generated documentation.

## Crate

A Rust *crate* is either a library or an executable program, referred to as
either a *library crate* or a *binary crate*, respectively.

Every [target](target-and-test-targets.md#target) defined for a Cargo [package](package-project-workspace-and-member.md#package) is a *crate*.

Loosely, the term *crate* may refer to either the source code of the target or
to the compiled artifact that the target produces. It may also refer to a
compressed package fetched from a [registry](registry-index-and-source.md#registry).

The source code for a given crate may be subdivided into [*modules*](#module).

## Module

Rust's module system is used to organize code into logical units called
*modules*, which provide isolated namespaces within the code.

The source code for a given [crate](#crate) may be subdivided into one or more
separate modules. This is usually done to organize the code into areas of
related functionality or to control the visible scope (public/private) of
symbols within the source (structs, functions, and so on).

A [`Cargo.toml`](manifest-and-lock-file.md#manifest) file is primarily concerned with the
[package](package-project-workspace-and-member.md#package) it defines, its crates, and the packages of the crates on
which they depend. Nevertheless, you will see the term "module" often when
working with Rust, so you should understand its relationship to a given crate.

Source: [`glossary`](https://doc.rust-lang.org/1.100.1/cargo/appendix/glossary.html).
