# About this guide: its parts and other compiler documentation

This guide is meant to help document how rustc – the Rust compiler – works,
as well as to help new contributors get involved in rustc development.

Note that this guide is intended as a reference; it's recommended that you search
for the docs you're looking for instead of reading them top to bottom.

There are several parts to this guide:

1. [Building and debugging `rustc`](building-and-debugging-rustc/how-to-build-and-run-the-compiler/download-rustc-and-library-tests.md):
   Contains information that should be useful no matter how you are contributing,
   about building, debugging, profiling, etc.
1. [Contributing to Rust](getting-started/where-to-start.md):
   Contains information that should be useful no matter how you are contributing,
   about procedures for contribution, using git and GitHub, stabilizing features, etc.
1. [Bootstrapping](bootstrapping/why-rust-compiles-itself.md):
   Describes how the Rust compiler builds itself using previous versions, including
   an introduction to the bootstrap process and debugging methods.
1. [High-level compiler architecture](high-level-compiler-architecture/how-the-guide-explains-the-compiler.md):
   Discusses the high-level architecture of the compiler and stages of the compile process.
1. [Source code representation](source-code-representation/source-code-representation.md):
   Describes the process of taking raw source code from the user
   and transforming it into various forms that the compiler can work with easily.
1. [Supporting infrastructure](supporting-infrastructure/command-line-arguments.md):
   Covers command-line argument conventions, compiler entry points like rustc_driver and
   rustc_interface, and the design and implementation of errors and lints.
1. [Analysis](analysis/analysis.md):
   Discusses the analyses that the compiler uses to check various properties of the code
   and inform later stages of the compile process (e.g., type checking).
1. [Mir to binaries](mir-to-binaries/from-mir-to-binaries.md): How linked executable machine code is generated.
1. [Appendices](mir-to-binaries/background-topics/free-variables-de-bruijn-and-variance.md) at the end with useful reference information.
   There are a few of these with different information, including a glossary.

### Constant change

Keep in mind that `rustc` is a real production-quality product,
being worked upon continuously by a sizeable set of contributors.
As such, it has its fair share of codebase churn and technical debt.
In addition, many of the ideas discussed throughout this guide are idealized designs
that are not fully realized yet.
All this makes keeping this guide completely up to date on everything very hard!

The guide itself is of course open source as well,
and the sources are hosted on [a GitHub repository](https://github.com/rust-lang/rustc-dev-guide/).
If you find any mistakes in the guide, please file an issue.
Even better, open a PR with a correction!

If you do contribute to the guide,
please see the corresponding [subsection on writing documentation in this guide](contributing-to-rust/writing-rustc-dev-guide-documentation.md).

> “‘All conditioned things are impermanent’ -
> when one sees this with wisdom, one turns away from suffering.”
> _The Dhammapada, verse 277_

## Other places to find information

This guide, the one you are currently reading,
contains information about how various parts of the compiler work,
and how to contribute to the compiler.

You might also find the following sites useful:

- [rustc API docs](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle) -- rustdoc documentation for the compiler, devtools, and internal tools
- [Forge](https://forge.rust-lang.org/) -- contains documentation about Rust infrastructure, team procedures, and more
- [`rust-lang/rust`](https://github.com/rust-lang/rust/)'s [LLM policy](https://forge.rust-lang.org/policies/llm-usage.html)
- [compiler-team](https://github.com/rust-lang/compiler-team/) -- the home-base for the Rust compiler team, with description
  of the team procedures, active working groups, and the team calendar.
- [std-dev-guide](https://std-dev-guide.rust-lang.org/) -- a similar guide for developing the standard library.
- [rust-analyzer book](https://rust-analyzer.github.io/book/) -- documentation for the rust-analyzer.
- [The t-compiler Zulip](https://rust-lang.zulipchat.com/#narrow/stream/131828-t-compiler)
- The [Rust Internals forum](http://internals.rust-lang.org), a place to ask questions and discuss Rust's internals
- The [Rust reference](../language/about-the-reference.md), even though it doesn't specifically talk about
  Rust's internals, is a great resource nonetheless
- Although out of date, [Tom Lee's great blog article](https://tomlee.co/2014/04/a-more-detailed-tour-of-the-rust-compiler/) is very helpful
- The [Rust Compiler Testing Docs](building-and-debugging-rustc/testing-the-compiler/kinds-of-tests.md)
- For [@bors](https://github.com/rust-lang/bors), [this cheat sheet](https://bors.rust-lang.org/help) is helpful
- Google is always helpful when programming.
  You can [search all Rust documentation](https://www.google.com/search?q=site:doc.rust-lang.org+your+query+here) (the standard library,
  the compiler, the books, the references, and the guides) to quickly find
  information about the language and compiler.
- You can also use Rustdoc's built-in search feature to find documentation on
  types and functions within the crates you're looking at.
  You can also search by type signature!
  For example, searching for `* -> vec` should find all functions that return a `Vec<T>`.
  _Hint:_ Find more tips and keyboard shortcuts by typing `?` on any Rustdoc page!

Source: [`about-this-guide`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/about-this-guide.md).
