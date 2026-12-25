# Updating LLVM: supported versions and kinds of update

Rust supports building against multiple LLVM versions:

* Tip-of-tree for the current LLVM development branch is usually supported within a few days.
  PRs for such fixes are tagged with `llvm-main`.
* The latest released major version is always supported.
* The one or two preceding major versions are usually supported in the sense that they are expected
  to build successfully and pass most tests.
  However, fixes for miscompilations often do not get
  backported to past LLVM versions, so using rustc with older versions of LLVM comes with an
  increased risk of soundness bugs.
  We strongly recommend using the latest version of LLVM.

By default, Rust uses its own fork in the [rust-lang/llvm-project repository](https://github.com/rust-lang/llvm-project).
This fork is based on a `release/$N.x` branch of the upstream project, where
`$N` is either the latest released major version, or the current major version
in release candidate phase.
The fork is never based on the `main` development branch.

Our LLVM fork only accepts:

* Backports of changes that have already landed upstream.
* Workarounds for build issues affecting our CI environment.

With the exception of one grandfathered-in patch for SGX enablement, we do not
accept functional patches that have not been upstreamed first.

There are three types of LLVM updates, with different procedures:

* Backports while the current major LLVM version is supported.
* Backports while the current major LLVM version is no longer supported (or
  the change is not eligible for upstream backport).
* Update to a new major LLVM version.

## New LLVM Release Updates

Unlike bugfixes,
updating to a new release of LLVM typically requires a lot more work.
This is where we can't reasonably cherry-pick commits backwards,
so we need to do a full update.
There's a lot of stuff to do here,
so let's go through each in detail.

Source: [`updating-llvm`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/backend/updating-llvm.md).
