# `--explain`, `--error-format`, `--color` and `--diagnostic-width`: reading and formatting error messages

## `--explain`: provide a detailed explanation of an error message

Each error of `rustc`'s comes with an error code; this will print
out a longer explanation of a given error.

## `--error-format`: control how errors are produced

This flag lets you control the format of messages. Messages are printed to
stderr. The valid options are:

- `human` - Human-readable output. This is the default.
- `json` - Structured JSON output. See [the JSON chapter](../json-output/message-kinds-and-diagnostics.md) for more detail.
- `short` - Short, one-line messages.

## `--color`: configure coloring of output

This flag lets you control color settings of the output. The valid options
are:

- `auto` - Use colors if output goes to a tty. This is the default.
- `always` -  Always use colors.
- `never` -  Never colorize output.

## `--diagnostic-width`: specify the terminal width for diagnostics

This flag takes a number that specifies the width of the terminal in characters.
Formatting of diagnostics will take the width into consideration to make them better fit on the screen.

Source: [`command-line-arguments`](https://doc.rust-lang.org/1.100.1/rustc/command-line-arguments.html#--explain-provide-a-detailed-explanation-of-an-error-message).
