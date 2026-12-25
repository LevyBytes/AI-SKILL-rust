# Lints vs. lint passes, and the `LintStore`

## Lints

This page documents some of the machinery around lint registration and how we
run lints in the compiler.

The [`LintStore`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint/struct.LintStore.html) is the central piece of infrastructure, around which everything rotates.
The `LintStore` is held as part of the [`Session`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_session/struct.Session.html), and it
gets populated with the list of lints shortly after the `Session` is created.

## Lints vs. lint passes

There are two parts to the linting mechanism within the compiler: lints and lint passes.
Unfortunately, a lot of the documentation we have refers to both of these as just "lints."

First, we have the lint declarations themselves,
and this is where the name and default lint level and other metadata come from.
These are normally defined by way of the [`declare_lint!`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_session/macro.declare_lint.html) macro,
which boils down to a static with type [`&rustc_lint_defs::Lint`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint_defs/struct.Lint.html)
(although this may change in the future,
as the macro is somewhat unwieldy to add new fields to,
like all macros).

We lint against direct declarations without the use of the macro.

Lint declarations don't carry any "state" - they are merely global identifiers
and descriptions of lints.
We assert at runtime that they are not registered twice (by lint name).

Lint passes are the meat of any lint.
Notably, there is not a one-to-one
relationship between lints and lint passes; a lint might not have any lint pass
that emits it, it could have many, or just one -- the compiler doesn't track
whether a pass is in any way associated with a particular lint, and frequently
lints are emitted as part of other work (e.g., type checking, etc.).

Source: [`lintstore`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/diagnostics/lintstore.md).
