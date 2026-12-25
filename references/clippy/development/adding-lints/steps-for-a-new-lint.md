# Adding a new lint: the steps in order

You are probably here because you want to add a new lint to Clippy. If this is
the first time you're contributing to Clippy, this document guides you through
creating an example lint from scratch.

To get started, we will create a lint that detects functions called `foo`,
because that's clearly a non-descriptive name.

- Adding a new lint
  - [Setup](#setup)
  - [Getting Started](creating-the-lint-files.md#getting-started)
    - [Defining Our Lint](creating-the-lint-files.md#defining-our-lint)
      - [Standalone](creating-the-lint-files.md#standalone)
      - [Specific Type](creating-the-lint-files.md#specific-type)
      - [Tests Location](creating-the-lint-files.md#tests-location)
  - [Testing](ui-tests.md#testing)
    - [Cargo lints](ui-tests.md#cargo-lints)
  - [Rustfix tests](rustfix-tests.md)
  - [Testing manually](testing-manually.md#testing-manually)
  - [Lint declaration](lint-declaration.md)
  - [Lint registration](lint-registration.md#lint-registration)
  - [Lint passes](choosing-a-lint-pass.md#lint-passes)
  - [Emitting a lint](emitting-a-lint.md#emitting-a-lint)
  - [Adding the lint logic](adding-the-lint-logic.md#adding-the-lint-logic)
  - [Specifying the lint's minimum supported Rust version (MSRV)](minimum-supported-rust-version.md#specifying-the-lints-minimum-supported-rust-version-msrv)
  - [Author lint](inspecting-code-while-writing-a-lint.md#author-lint)
  - [Print HIR lint](inspecting-code-while-writing-a-lint.md#print-hir-lint)
  - [Documentation](documenting-the-lint.md#documentation)
  - [Running rustfmt](pull-request-checklist.md#running-rustfmt)
  - [Debugging](inspecting-code-while-writing-a-lint.md#debugging)
  - [Conflicting lints](categories-for-conflicting-lints.md#conflicting-lints)
  - [PR Checklist](pull-request-checklist.md#pr-checklist)
  - [Adding configuration to a lint](adding-configuration-to-a-lint.md#adding-configuration-to-a-lint)
  - [Cheat Sheet](cheat-sheet.md#cheat-sheet)

## Setup

See the [Basics](../basics/get-the-code.md#get-the-code) documentation.

Source: [`adding_lints`](https://doc.rust-lang.org/1.100.1/clippy/development/adding_lints.html).
