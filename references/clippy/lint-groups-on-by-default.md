# Lint groups on by default: correctness, suspicious, complexity, perf and style

## Clippy's Lints

Clippy offers a bunch of additional lints, to help its users write more correct
and idiomatic Rust code. A full list of all lints, that can be filtered by
category, lint level or keywords, can be found in the [Clippy lint
documentation](https://rust-lang.github.io/rust-clippy/).

This chapter provides details about the different lint categories, which kind
of lints they offer, and recommended actions when you should see a lint out of
that category. For examples, see the [Clippy lint documentation](https://rust-lang.github.io/rust-clippy/) and filter by
category. For an overview of these categories, see the
[introduction](lint-categories-and-default-levels.md).

The different lint groups were defined in the [Clippy 1.0 RFC](https://github.com/rust-lang/rfcs/blob/master/text/2476-clippy-uno.md#lint-audit-and-categories).

## Correctness

The `clippy::correctness` group is the only lint group in Clippy whose lints are
deny-by-default and abort the compilation when triggered. This is for good
reason: if you see a `correctness` lint, it means that your code is outright
wrong or useless, and you should try to fix it.

Lints in this category are carefully picked and should be free of false
positives. So just `#[allow]`ing those lints is not recommended.

## Suspicious

The `clippy::suspicious` group is similar to the correctness lints in that it
contains lints that trigger on code that is really _sus_ and should be fixed. As
opposed to correctness lints, it might be possible that the linted code is
intentionally written like it is.

It is still recommended to fix code that is linted by lints out of this group
instead of `#[allow]`ing the lint. In case you intentionally have written code
that offends the lint you should specifically and locally `#[allow]` the lint
and add give a reason why the code is correct as written.

## Complexity

The `clippy::complexity` group offers lints that give you suggestions on how to
simplify your code. It mostly focuses on code that can be written in a shorter
and more readable way, while preserving the semantics.

If you should see a complexity lint, it usually means that you can remove or
replace some code, and it is recommended to do so. However, if you need the more
complex code for some expressiveness reason, it is recommended to allow
complexity lints on a case-by-case basis.

## Perf

The `clippy::perf` group gives you suggestions on how you can increase the
performance of your code. Those lints are mostly about code that the compiler
can't trivially optimize, but has to be written in a slightly different way to
make the optimizer job easier.

Perf lints are usually easy to apply, and it is recommended to do so.

## Style

The `clippy::style` group is mostly about writing idiomatic code. Because style
is subjective, this lint group is the most opinionated warn-by-default group in
Clippy.

If you see a style lint, applying the suggestion usually makes your code more
readable and idiomatic. But because we know that this is opinionated, feel free
to sprinkle `#[allow]`s for style lints in your code or `#![allow]` a style lint
on your whole crate if you disagree with the suggested style completely.

Source: [`lints`](https://doc.rust-lang.org/1.100.1/clippy/lints.html).
