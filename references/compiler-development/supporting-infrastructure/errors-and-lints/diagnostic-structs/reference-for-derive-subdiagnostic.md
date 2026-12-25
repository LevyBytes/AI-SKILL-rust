# Reference for `#[derive(Subdiagnostic)]`

`#[derive(Subdiagnostic)]` supports the following attributes:

- `#[label("message")]`, `#[help("message")]`, `#[warning("message")]` or `#[note("message")]`
  - _Applied to struct or enum variant.
    Mutually exclusive with struct/enum variant attributes._
  - _Mandatory_
  - Defines the type to be representing a label, help or note.
  - Message (_Mandatory_)
    - The diagnostic message that will be shown to the user.
    - See [translation documentation](../translation/status-and-writing-diagnostics.md).
- `#[suggestion("message", code = "...", applicability = "...", style = "...")]`
  - _Applied to struct or enum variant.
    Mutually exclusive with struct/enum variant attributes._
  - _Mandatory_
  - Defines the type to be representing a suggestion.
  - Message (_Mandatory_)
    - The diagnostic message that will be shown to the user.
    - See [translation documentation](../translation/status-and-writing-diagnostics.md).
  - `code = "..."`/`code("...", ...)` (_Mandatory_)
    - One or multiple format strings indicating the code to be suggested as a replacement.
      Multiple values signify multiple possible replacements.
  - `applicability = "..."` (_Optional_)
    - _Mutually exclusive with `#[applicability]` on a field._
    - Value is the applicability of the suggestion.
    - String which must be one of:
      - `machine-applicable`
      - `maybe-incorrect`
      - `has-placeholders`
      - `unspecified`
  - `style = "..."` (_Optional_)
    - Value is the style of the suggestion.
    - String which must be one of:
      - `normal` (the default)
      - `short`
      - `hidden`
      - `verbose`
      - `tool-only`
- `#[multipart_suggestion("message", applicability = "...", style = "...")]`
  - _Applied to struct or enum variant.
    Mutually exclusive with struct/enum variant attributes._
  - _Mandatory_
  - Defines the type to be representing a multipart suggestion.
  - Message (_Mandatory_): see `#[suggestion]`
  - `applicability = "..."` (_Optional_): see `#[suggestion]`
  - `style = "..."` (_Optional_): see `#[suggestion]`
- `#[primary_span]` (_Mandatory_ for labels and suggestions; _optional_ otherwise; not applicable
to multipart suggestions)
  - _Applied to `Span` fields._
  - Indicates the primary span of the subdiagnostic.
- `#[suggestion_part(code = "...")]` (_Mandatory_; only applicable to multipart suggestions)
  - _Applied to `Span` fields._
  - Indicates the span to be one part of the multipart suggestion.
  - `code = "..."` (_Mandatory_)
    - Value is a format string indicating the code to be suggested as a replacement.
- `#[applicability]` (_Optional_; only applicable to (simple and multipart) suggestions)
  - _Applied to `Applicability` fields._
  - Indicates the applicability of the suggestion.

Source: [`diagnostic-structs`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/diagnostics/diagnostic-structs.md#reference-for-derivesubdiagnostic).
