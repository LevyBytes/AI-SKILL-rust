# Test directives

- Open when writing the first `//@` comment of a test or searching `TestProps` for one that the guide leaves out. [Compiletest directives: syntax and where they are defined](directive-syntax-and-listing.md).
- Open when looking up which exit status or build result each directive requires. [Controlling outcome expectations: `check-pass` to `run-crash`](outcome-expectations.md).
- Open when looking up `check-run-results`, `error-pattern`, `normalize-stderr` or `run-rustfix`. [Controlling output snapshots and normalizations](output-snapshots-and-normalizations.md).
- Open when a test must be skipped or restricted by target, architecture, OS, pointer width, stage, channel or compare mode. [Controlling when tests are run: `ignore-*` and `only-*` directives](ignore-and-only-conditions.md).
- Open when a test depends on `asm!`, a sanitizer, threads, debug assertions, a crate type, an LLVM component or `min-llvm-version`. [Controlling when tests are run: `needs-*` directives, codegen backends and LLVM versions](needs-directives-and-llvm-versions.md).
- Open when a test needs extra `rustc` options, environment variables or a range of editions. [Affecting how tests are built: `compile-flags`, `edition` and `rustc-env`](affecting-how-tests-are-built.md).
- Open when checking the value syntax and supported suites for helper crates. [Auxiliary builds: table of `aux-*` and `proc-macro` directives](auxiliary-builds.md).
- Open when a `compile-flags` value must contain the path of the test or of its output directory. [Substitutions: `{{src-base}}`, `{{build-base}}` and other variables](substitutions.md).
- Open when FileCheck or `llvm-cov` needs other flags in a codegen, assembly, MIR or coverage test. [Assembly and tool-specific directives: `assembly-output`, `skip-filecheck` and flags](assembly-and-tool-directives.md).
- Open when passing options to `rustdoc` in a test or finding the checks of its HTML, search and JSON suites. [Rustdoc directives: `doc-flags` and suite-specific sets](rustdoc-directives.md).
- Open when looking up a `//@` comment that fits no other group, such as a link to a Reference rule. [Pretty printing and misc directives: `revisions`, `forbid-output` and `reference`](pretty-printing-and-misc.md).
- Open when tidy complains about a missing `needs-llvm-components` or an unknown revision name in a test. [Tidy specific directives](tidy-specific-directives.md).
- Open when compiletest lacks a needed `//@` comment and `directives.rs` must learn to read it. [Adding a directive: `TestProps` property and parser](adding-a-directive-and-its-parser.md).
- Open when a parsed property such as `failure-status` must now alter what `TestCx` checks in `runtest.rs`. [Implementing the behavior change of a new directive](implementing-the-behavior-change.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
