# `clippy::uninlined_format_args` (pedantic)

Group: `clippy::pedantic`. Default level: allow. Added in: 1.66.0.

Message: using non-inlined variables in `format!` calls

## What it does

Detect when a variable is not inlined in a format string,
and suggests to inline it.

## Why is this bad?

Non-inlined code is slightly more difficult to read and understand,
as it requires arguments to be matched against the format string.
The inlined syntax, where allowed, is simpler.

## Example

```rust,no_run
# let var = 42;
# let width = 1;
# let prec = 2;
format!("{}", var);
format!("{:?}", var);
format!("{v:?}", v = var);
format!("{0} {0}", var);
format!("{0:1$}", var, width);
format!("{:.*}", prec, var);
```

Use instead:

```rust,no_run
# let var = 42;
# let width = 1;
# let prec = 2;
format!("{var}");
format!("{var:?}");
format!("{var:?}");
format!("{var} {var}");
format!("{var:width$}");
format!("{var:.prec$}");
```

If `allow-mixed-uninlined-format-args` is set to `false` in clippy.toml,
the following code will also trigger the lint:

```rust,no_run
# let var = 42;
format!("{} {}", var, 1+2);
```

Use instead:

```rust,no_run
# let var = 42;
format!("{var} {}", 1+2);
```

## Known Problems

If a format string contains a numbered argument that cannot be inlined
nothing will be suggested, e.g. `println!("{0}={1}", var, 1+2)`.

## Configuration

- [`allow-mixed-uninlined-format-args`](../../configuration/lint-configuration/code-style/format-raw-string-and-macro-brace-options.md#allow-mixed-uninlined-format-args): Whether to allow mixed uninlined format args, e.g. `format!("{} {}", a, foo.bar)` (default: `true`)
- [`msrv`](../../configuration/lint-configuration/msrv.md) (default: `current version`)

Source: [`format_args.rs`](https://github.com/rust-lang/rust/blob/1.100.1/src/tools/clippy/clippy_lints/src/format_args.rs#L115).
