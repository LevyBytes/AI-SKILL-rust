# Coding for correctness: exhaustive matches, `TODO` comments and types that enforce invariants

Beyond formatting, there are a few other tips that are worth following.

## Prefer exhaustive matches

Using `_` in a match is convenient, but it means that when new
variants are added to the enum, they may not get handled correctly.
Ask yourself: if a new variant were added to this enum, what's the
chance that it would want to use the `_` code, versus having some other treatment?
Unless the answer is "low", then prefer an exhaustive match.

The same advice applies to `if let` and `while let`,
which are effectively tests for a single variant.

## Use "TODO" comments for things you don't want to forget

As a useful tool to yourself, you can insert a `// TODO` comment
for something that you want to get back to before you land your PR:

```rust,ignore
fn do_something() {
    if something_else {
        unimplemented!(); // TODO write this
    }
}
```

The tidy script will report an error for a `// TODO` comment, so this
code would not be able to land until the TODO is fixed (or removed).

This can also be useful in a PR as a way to signal from one commit that you are
leaving a bug that a later commit will fix:

```rust,ignore
if foo {
    return true; // TODO wrong, but will be fixed in a later commit
}
```

If you want to leave a note in the codebase, use `// FIXME` instead.

## Follow the style of surrounding code

Use existing helpers and avoid duplicating logic or validation.

## [Avoid duplicated sources of truth](https://react.dev/learn/choosing-the-state-structure)

Trying to keep data in sync between two different places is a code smell.

## Use types to enforce invariants

When practical, [make invalid states unrepresentable](https://kentcdodds.com/blog/make-impossible-states-impossible), [not just checked at construction time](https://lexi-lambda.github.io/blog/2020/11/01/names-are-not-type-safety/).

## Write useful comments

[Write comments that say *why*](https://mitcommlab.mit.edu/broad/commkit/coding-and-comment-style/) you have done a thing, not *what* you have done.
It's ok to go into detail about non-obvious bugs.

## Preserve existing behavior

Consider platform differences and error cases.
Look for relevant tests that exercise the edge cases.

## Work in small steps

Work in small, independently testable steps.
Run the relevant tests after every meaningful change, so you know where you first went wrong.

## Using crates from crates.io

See the [crates.io dependencies](../../building-and-debugging-rustc/crates-io-dependencies.md) section.

Source: [`conventions`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/conventions.md#coding-for-correctness).
