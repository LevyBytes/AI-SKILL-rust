# Cargo options for output: `--verbose`, `--quiet`, `--color` and `--message-format`

**`-v`**, **`--verbose`**

Every command of the Cargo manual takes this option.

Use verbose output. May be specified twice for “very verbose” output which
includes extra output such as dependency warnings and build script output.
May also be specified with the `term.verbose`
[config value](../../cargo-reference/configuration/config-files-and-precedence.md).

**`-q`**, **`--quiet`**

Every command of the Cargo manual takes this option.

Do not print cargo log messages.
May also be specified with the `term.quiet`
[config value](../../cargo-reference/configuration/config-files-and-precedence.md).

**`--color` *when***

Every command of the Cargo manual takes this option.

Control when colored output is used. Valid values:

- `auto` (default): Automatically detect if color support is available on the terminal.
- `always`: Always display colors.
- `never`: Never display colors.

May also be specified with the `term.color`
[config value](../../cargo-reference/configuration/config-files-and-precedence.md).

**`--message-format` *fmt***

Commands with this option: `bench`, `build`, `check`, `doc`, `fix`, `run`, `rustc`, `rustdoc`, `test`, `install`.

The output format for diagnostic messages. Can be specified multiple times
and consists of comma-separated values. Valid values:

- `human` (default): Display in a human-readable text format. Conflicts with `short` and `json`.
- `short`: Emit shorter, human-readable text messages. Conflicts with `human` and `json`.
- `json`: Emit JSON messages to stdout. See [the reference](../../cargo-reference/external-tools/json-messages-from-a-build.md#json-messages) for more details. Conflicts with `human` and `short`.
- `json-diagnostic-short`: Ensure the `rendered` field of JSON messages contains the “short” rendering from rustc. Cannot be used with `human` or `short`.
- `json-diagnostic-rendered-ansi`: Ensure the `rendered` field of JSON messages contains embedded ANSI color codes for respecting rustc’s default color scheme. Cannot be used with `human` or `short`.
- `json-render-diagnostics`: Instruct Cargo to not include rustc diagnostics in JSON messages printed, but instead Cargo itself should render the JSON diagnostics coming from rustc. Cargo’s own JSON diagnostics and others coming from rustc are still emitted. Cannot be used with `human` or `short`.

Source: [`cargo-build`](https://doc.rust-lang.org/1.100.1/cargo/commands/cargo-build.html#display-options).
