# `clippy::fn_params_excessive_bools` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.43.0.

Message: using too many bools in function parameters

## What it does

Checks for excessive use of bools in function declarations.

## Why is this bad?

Boolean parameters obscure meaning at the call site. The reader has to
remember what each `true` or `false` means and which position each flag
belongs in, with no help from the type system.

The best replacement depends on what role the bool plays:

- Use a two-variant enum when one parameter selects a mode.
- Split one function into two named operations when the choices are
  distinct actions.
- Group multiple related flags into a struct or options type when they
  travel together.
- Move the setting onto `self` or an existing config/context parameter
  when it is really part of the surrounding state.

This optimizes for readability of the calling code, which future readers
encounter more often than the function declaration.

The `max-fn-params-bools` configuration accepts `0`, which lints on any
function with a bool parameter.

## Example

```rust,ignore
fn render_document(show_hidden: bool, is_draft: bool) { ... }
```

Use instead:

```rust,ignore
enum Visibility {
    ShowHidden,
    HideHidden,
}

enum DocumentKind {
    Draft,
    Final,
}

fn render_document(visibility: Visibility, kind: DocumentKind) { ... }

// or split the operation when the choices are distinct
fn render_draft() { ... }
fn render_final() { ... }
```

## Configuration

- [`max-fn-params-bools`](../../configuration/lint-configuration/size-and-complexity-limits/passed-value-variant-error-and-include-sizes.md#max-fn-params-bools): The maximum number of bool parameters a function can have. Use `0` to lint on any function with a bool parameter. (default: `3`)

Source: [`excessive_bools.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/excessive_bools.rs#L11).
