# JSON Output: message kinds and diagnostics

## JSON Output

This chapter documents the JSON structures emitted by `rustc`. JSON may be
enabled with the [`--error-format=json` flag](../command-line-arguments/error-format-color-width-and-explain.md). Additional
options may be specified with the [`--json` flag](../command-line-arguments/json-messages.md) which can
change which messages are generated, and the format of the messages.

JSON messages are emitted one per line to stderr.

If parsing the output with Rust, the
[`cargo_metadata`](https://crates.io/crates/cargo_metadata) crate provides
some support for parsing the messages.

Each type of message has a `$message_type` field which can be used to
distinguish the different formats. When parsing, care should be taken
to be forwards-compatible with future changes to the format. Optional
values may be `null`. New fields may be added. Enumerated fields like
"level" or "suggestion_applicability" may add new values.

## Diagnostics

Diagnostic messages provide errors or possible concerns generated during
compilation. `rustc` provides detailed information about where the diagnostic
originates, along with hints and suggestions.

Diagnostics are arranged in a parent/child relationship where the parent
diagnostic value is the core of the diagnostic, and the attached children
provide additional context, help, and information.

Diagnostics have the following format:

The full example is in [message-kinds-and-diagnostics-example.js](../../../assets/compiler/message-kinds-and-diagnostics-example.js), 180 lines.

Source: [`json`](https://doc.rust-lang.org/1.100.1/rustc/json.html).
