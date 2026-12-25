# Reference for `#[derive(Diagnostic)]`

`#[derive(Diagnostic)]` supports the following attributes:

- `#[diag("message", code = "...")]`
  - _Applied to struct or enum variant._
  - _Mandatory_
  - Defines the text and error code to be associated with the diagnostic.
  - Message (_Mandatory_)
    - The diagnostic message which will be shown to the user.
    - See [translation documentation](../translation/status-and-writing-diagnostics.md).
  - `code = "..."` (_Optional_)
    - Specifies the error code.
- `#[note("message")]` (_Optional_)
  - _Applied to struct or struct fields of type `Span`, `Option<()>`, `bool`, or `()`._
  - Adds a note subdiagnostic.
  - Value is the note's message.
  - If applied to a `Span` field, creates a spanned note.
- `#[help("message")]` (_Optional_)
  - _Applied to struct or struct fields of type `Span`, `Option<()>`, `bool`, or `()`._
  - Adds a help subdiagnostic.
  - Value is the help message.
  - If applied to a `Span` field, creates a spanned help.
- `#[label("message")]` (_Optional_)
  - _Applied to `Span` fields._
  - Adds a label subdiagnostic.
  - Value is the label's message.
- `#[warning("message")]` (_Optional_)
  - _Applied to struct or struct fields of type `Span`, `Option<()>`, `bool`, or `()`._
  - Adds a warning subdiagnostic.
  - Value is the warning's message.
- `#[suggestion("message", code = "...", applicability = "...", style = "...")]`
  (_Optional_)
  - _Applied to `(Span, MachineApplicability)` or `Span` fields._
  - Adds a suggestion subdiagnostic.
  - Message (_Mandatory_)
    - Value is the suggestion message that will be shown to the user.
    - See [translation documentation](../translation/status-and-writing-diagnostics.md).
  - `code = "..."`/`code("...", ...)` (_Mandatory_)
    - One or multiple format strings indicating the code to be suggested as a replacement.
      Multiple values signify multiple possible replacements.
  - `applicability = "..."` (_Optional_)
    - String which must be one of `machine-applicable`, `maybe-incorrect`,
      `has-placeholders` or `unspecified`.
  - `style = "..."` (_Optional_)
    - Value is the style of the suggestion.
    - String which must be one of `normal`, `short`, `hidden`, `verbose` or `tool-only`.
- `#[subdiagnostic]`
  - _Applied to a type that implements `Subdiagnostic` (from `#[derive(Subdiagnostic)]`)._
  - Adds the subdiagnostic represented by the subdiagnostic struct.
- `#[primary_span]` (_Optional_)
  - _Applied to `Span` fields on `Subdiagnostic`s.
  - Indicates the primary span of the diagnostic.

Source: [`diagnostic-structs`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/diagnostics/diagnostic-structs.md#reference-for-derivediagnostic).
