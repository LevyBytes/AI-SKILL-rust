# `clippy::cognitive_complexity` (restriction)

Group: `clippy::restriction`. Default level: allow. Added in: 1.35.0.

Message: functions that should be split up into multiple functions

## What it does

We used to think it measured how hard a method is to understand.

## Why is this bad?

Ideally, we would like to be able to measure how hard a function is
to understand given its context (what we call its Cognitive Complexity).
But that's not what this lint does. See "Known problems"

## Known problems

The true Cognitive Complexity of a method is not something we can
calculate using modern technology. This lint has been left in
`restriction` so as to not mislead users into using this lint as a
measurement tool.

For more detailed information, see [rust-clippy#3793](https://github.com/rust-lang/rust-clippy/issues/3793)

## Lints to consider instead of this

* [`excessive_nesting`](../branches-and-returns/excessive-nesting-lint.md)
* [`too_many_lines`](too-many-lines-lint.md)

## Past names

- `clippy::cyclomatic_complexity`

## Configuration

- [`cognitive-complexity-threshold`](../../configuration/lint-configuration/size-and-complexity-limits/function-type-and-trait-bound-limits.md#cognitive-complexity-threshold): The maximum cognitive complexity a function can have (default: `25`)

Source: [`cognitive_complexity.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/cognitive_complexity.rs#L15).
