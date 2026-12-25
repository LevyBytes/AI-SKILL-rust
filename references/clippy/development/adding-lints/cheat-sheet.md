# Links to the utilities and compiler types every lint uses

## Cheat Sheet

Here are some pointers to things you are likely going to need for every lint:

* [Clippy utils](https://doc.rust-lang.org/nightly/nightly-rustc/clippy_utils/index.html) - Various helper functions. Maybe the function you need
  is already in here ([`implements_trait`](https://doc.rust-lang.org/nightly/nightly-rustc/clippy_utils/ty/fn.implements_trait.html), [`snippet`](https://doc.rust-lang.org/nightly/nightly-rustc/clippy_utils/source/fn.snippet.html), etc)
* [Clippy diagnostics](https://github.com/rust-lang/rust-clippy/blob/master/clippy_utils/src/diagnostics.rs)
* [Let chains](https://github.com/rust-lang/rust/pull/94927)
* [`from_expansion`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_span/struct.Span.html#method.from_expansion) and
  [`in_external_macro`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_span/struct.Span.html#method.in_external_macro)
* [`Span`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_span/struct.Span.html)
* [`Applicability`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_errors/enum.Applicability.html)
* [Common tools for writing lints](../common-tools/overview-and-compiler-guide-links.md) helps with
  common operations
* [The rustc-dev-guide](../../../compiler-development/getting-started/where-to-start.md) explains a lot of internal compiler
  concepts
* [The nightly rustc docs](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/) which has been linked to throughout
  this guide

For `EarlyLintPass` lints:

* [`EarlyLintPass`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint/trait.EarlyLintPass.html)
* [`rustc_ast::ast`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_ast/ast/index.html)

For `LateLintPass` lints:

* [`LateLintPass`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_lint/trait.LateLintPass.html)
* [`Ty::TyKind`](https://doc.rust-lang.org/nightly/nightly-rustc/rustc_middle/ty/sty/index.html)

While most of Clippy's lint utils are documented, most of rustc's internals lack
documentation currently. This is unfortunate, but in most cases you can probably
get away with copying things from existing similar lints. If you are stuck,
don't hesitate to ask on [Zulip](https://rust-lang.zulipchat.com/#narrow/stream/t-clippy) or in the issue/PR.

Source: [`adding_lints`](https://doc.rust-lang.org/1.100.1/clippy/development/adding_lints.html#cheat-sheet).
