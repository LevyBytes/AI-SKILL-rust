# Standard library changes: preludes, special behavior and the library's own edition

## Preludes

Each edition comes with a specific prelude of the standard library.
These are implemented as regular modules in [`core::prelude`](../../../core/prelude/core-prelude-and-editions.md) and [`std::prelude`](../../../std/prelude-module.md).
New items can be added to the prelude, just beware that this can conflict with user's pre-existing
code.
Usually a [migration lint](migration-lints.md#migration-lints) should be used to migrate existing code to avoid the conflict.
For example, [`rust_2021_prelude_collisions`](../../../compiler/lint-list/editions/rust-2021-prelude-collisions-lint.md) is used to handle the collisions with the new traits
in 2021.

## Customized language behavior

Usually it is not possible to make breaking changes to the standard library.
In some rare cases, the teams may decide that the behavior change is important enough to break this
rule.
The downside is that this requires special handling in the compiler to be able to distinguish when
the old and new signatures or behaviors should be used.

One example is the change in method resolution for [`into_iter()` of arrays](../../../editions/rust-2021/into-iterator-for-arrays.md).
This was implemented with the `#[rustc_skip_array_during_method_dispatch]` attribute on the
`IntoIterator` trait which then tells the compiler to consider an alternate trait resolution choice
based on the edition.

Another example is the [`panic!` macro changes](../../../editions/rust-2021/panic-macro-consistency.md).
This required defining multiple panic macros, and having the built-in panic macro implementation
determine the appropriate way to expand it.
This also included the [`non_fmt_panics`](../../../compiler/lint-list/attributes-and-macros/non-fmt-panics-lint.md) [migration lint](migration-lints.md#migration-lints) to adjust old code to the new form, which
required the `rustc_diagnostic_item` attribute to detect the usage of the panic macro.

In general it is recommended to avoid these special cases except for very high value situations.

## Migrating the standard library edition

Updating the edition of the standard library itself roughly involves the following process:

- Wait until the newly stabilized edition has reached beta and the bootstrap compiler has been updated.
- Apply migration lints.
  This can be an involved process since some code is in external submodules[^std-submodules], and the standard library makes heavy use of conditional compilation.
  Also, running `cargo fix --edition` can be impractical on the standard library itself.
  One approach is to individually add `#![warn(...)]` at the top of each crate for each lint, run `./x check library`, apply the migrations, remove the `#![warn(...)]` and commit each migration separately.
  You'll likely need to run `./x check` with `--target` for many different targets to get full coverage (otherwise you'll likely spend days or weeks getting CI to pass)[^ed-docker].
  See also the [advanced migration guide](../../../editions/what-are-editions/how-migrations-work-and-broken-code.md) for more tips.
    - Apply migrations to [`backtrace-rs`](https://github.com/rust-lang/backtrace-rs/).
      [Example for 2024](https://github.com/rust-lang/backtrace-rs/pull/700).
      Note that this doesn't update the edition of the crate itself because that is published independently on crates.io, and that would otherwise restrict the minimum Rust version.
      Consider adding some `#![deny()]` attributes to avoid regressions until its edition gets updated.
    - Apply migrations to [`stdarch`](https://github.com/rust-lang/stdarch/), and update its edition, and formatting.
      [Example for 2024](https://github.com/rust-lang/stdarch/pull/1710).
    - Post PRs to update the backtrace and stdarch submodules, and wait for those to land.
    - Apply migration lints to the standard library crates, and update their edition.
      It is recommended to work one crate at a time, starting with `core`.
      [Example for 2024](https://github.com/rust-lang/rust/pull/138162).

[^std-submodules]: This will hopefully change in the future to pull these submodules into `rust-lang/rust`.
[^ed-docker]: You'll also likely need to do a lot of testing for different targets, and this is where [docker testing](../../building-and-debugging-rustc/testing-the-compiler/testing-with-ci/running-ci-jobs-locally-with-docker.md) comes in handy.

Source: [`editions`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/guides/editions.md#standard-library-changes).
