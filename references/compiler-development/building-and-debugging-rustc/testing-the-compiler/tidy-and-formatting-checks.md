# Tidy and formatting checks: `./x test tidy` and `./x fmt`

## Tidy

Tidy is a custom tool used for validating source code style and formatting conventions,
such as rejecting long lines.
There is more information in the
[section on coding conventions](../../contributing-to-rust/coding-conventions/formatting-and-the-tidy-script.md) or the [Tidy Readme](https://github.com/rust-lang/rust/blob/HEAD/src/tools/tidy/Readme.md).

> Examples: `./x test tidy`

## Formatting

Rustfmt is integrated with the build system to enforce uniform style across the compiler.
The formatting check is automatically run by the Tidy tool mentioned above.

Examples:

| Command                 | Description                                                        |
|-------------------------|--------------------------------------------------------------------|
| `./x fmt --check`       | Checks formatting and exits with an error if formatting is needed. |
| `./x fmt`               | Runs rustfmt across the entire codebase.                           |
| `./x test tidy --bless` | First runs rustfmt to format the codebase, then runs tidy checks.  |

Source: [`intro`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/tests/intro.md#tidy).
