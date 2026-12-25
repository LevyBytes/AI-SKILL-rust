# Glossary: Cargo and package manager

## Cargo

*Cargo* is the Rust [*package manager*](#package-manager), and the primary
topic of this book.

## Package manager

Broadly speaking, a *package manager* is a program (or collection of related
programs) in a software ecosystem that automates the process of obtaining,
installing, and upgrading artifacts. Within a programming language ecosystem,
a package manager is a developer-focused tool whose primary functionality is
to download library artifacts and their dependencies from some central
repository; this capability is often combined with the ability to perform
software builds (by invoking the language-specific compiler).

[*Cargo*](#cargo) is the package manager within the Rust ecosystem. Cargo
downloads your Rust [package](package-project-workspace-and-member.md#package)’s dependencies
([*artifacts*](crate-module-and-artifact.md#artifact) known as [*crates*](crate-module-and-artifact.md#crate)), compiles your
packages, makes distributable packages, and (optionally) uploads them to
[crates.io](https://crates.io/), the Rust community’s [*package registry*](registry-index-and-source.md#registry).

Source: [`glossary`](https://doc.rust-lang.org/1.100.1/cargo/appendix/glossary.html#cargo).
