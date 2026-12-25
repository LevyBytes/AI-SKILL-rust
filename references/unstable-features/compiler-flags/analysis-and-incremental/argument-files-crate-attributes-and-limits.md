# `-Z` flags for input and limits: `shell-argfiles`, `allow-features`, `crate-attr`, `hint-msrv`, `min-recursion-limit`, `move-size-limit` and `tiny-const-eval-limit`

## `shell-argfiles`

The `-Zshell-argfiles` compiler flag allows argfiles to be parsed using POSIX
"shell-style" quoting. When enabled, the compiler will use `shlex` to parse the
arguments from argfiles specified with `@shell:<path>`.

Because this feature controls the parsing of input arguments, the
`-Zshell-argfiles` flag must be present before the argument specifying the
shell-style argument file.

## `allow-features`

This feature is perma-unstable and has no tracking issue.

This flag allows limiting the features which can be enabled with `#![feature(...)]` attributes.
By default, all features are allowed on nightly and no features are allowed on stable or beta (but see [`RUSTC_BOOTSTRAP`](../../compiler-environment-variables/rustc-bootstrap-variable.md)).

Features are comma-separated, for example `-Z allow-features=ffi_pure,f16`.
If the flag is present, any feature listed will be allowed and any feature not listed will be disallowed.
Any unrecognized feature is ignored.

## `crate-attr`

The tracking issue for this feature is: [#138287](https://github.com/rust-lang/rust/issues/138287).

The `-Z crate-attr` flag allows you to inject attributes into the crate root.
For example, `-Z crate-attr=crate_name="test"` acts as if `#![crate_name="test"]` were present before the first source line of the crate root.

To inject multiple attributes, pass `-Z crate-attr` multiple times.

Formally, the expansion behaves as follows:

1. The crate is parsed as if `-Z crate-attr` were not present.
2. The attributes in `-Z crate-attr` are parsed.
3. The attributes are injected at the top of the crate root.
4. Macro expansion is performed.

## `hint-msrv`

The tracking issue for this feature is: [#157574](https://github.com/rust-lang/rust/issues/157574).

This feature allows you to specify a minimum Rust version for the crate, which will affect lint
emission. If following a lint suggestion would raise the MSRV above the provided value, it should
not be emitted.

## `min-recursion-limit`

This flag sets a minimum recursion limit for the compiler. The final recursion limit is calculated as `max(min_recursion_limit, recursion_limit_from_crate)`. This cannot ever lower the recursion limit. Unless the current crate has an explicitly low `recursion_limit` attribute, any value less than the current default does not have an effect.

The recursion limit affects (among other things):

- macro expansion
- the trait solver
- const evaluation
- query depth

This flag is particularly useful when using the next trait solver (`-Z next-solver`), which may require a higher recursion limit for crates that were compiled successfully with the old solver.

## `move_size_limit`

The `-Zmove-size-limit=N` compiler flag enables `large_assignments` lints which
will warn when moving objects whose size exceeds `N` bytes.

Lint warns only about moves in functions that participate in code generation.
Consequently it will be ineffective for compiler invocation that emit
metadata only, i.e., `cargo check` like workflows.

## `tiny-const-eval-limit`

The `-Ztiny-const-eval-limit` compiler flag sets a tiny, non-configurable limit for const eval.
This flag should only be used by const eval tests in the rustc test suite.

Source: [`shell-argfiles`](https://doc.rust-lang.org/1.100.1/unstable-book/compiler-flags/shell-argfiles.html), [`allow-features`](https://doc.rust-lang.org/1.100.1/unstable-book/compiler-flags/allow-features.html), [`crate-attr`](https://doc.rust-lang.org/1.100.1/unstable-book/compiler-flags/crate-attr.html), [`hint-msrv`](https://doc.rust-lang.org/1.100.1/unstable-book/compiler-flags/hint-msrv.html), [`min-recursion-limit`](https://doc.rust-lang.org/1.100.1/unstable-book/compiler-flags/min-recursion-limit.html), [`move-size-limit`](https://doc.rust-lang.org/1.100.1/unstable-book/compiler-flags/move-size-limit.html), [`tiny-const-eval-limit`](https://doc.rust-lang.org/1.100.1/unstable-book/compiler-flags/tiny-const-eval-limit.html).
