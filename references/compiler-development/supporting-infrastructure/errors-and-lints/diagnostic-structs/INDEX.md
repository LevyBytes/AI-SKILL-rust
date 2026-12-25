# Diagnostic and subdiagnostic structs

- Open when turning an error into a struct with a message, code and annotated fields, or judging whether a manual impl is needed. [Diagnostic and subdiagnostic structs: `#[derive(Diagnostic)]` with `#[diag]`, labels and spans](derive-diagnostic.md).
- Open when adding an optional help text or a code replacement to a diagnostic struct, reading the generated impl or emitting an instance. [`#[derive(Diagnostic)]`: notes without a span, `#[suggestion]` fields and `emit_err`](suggestion-attributes-and-emit-err.md).
- Open when looking up where an attribute such as `#[diag]`, `#[label]` or `#[primary_span]` is allowed and what it takes. [Reference for `#[derive(Diagnostic)]`](reference-for-derive-diagnostic.md).
- Open when a label, note or suggestion is added only under some condition and should be its own type. [`#[derive(Subdiagnostic)]`](derive-subdiagnostic.md).
- Open when a message variable shows the value of another part of the same error. [Argument sharing and isolation between subdiagnostics](argument-sharing-and-isolation.md).
- Open when looking up `#[multipart_suggestion]`, `#[suggestion_part]` or `#[applicability]` and their fields. [Reference for `#[derive(Subdiagnostic)]`](reference-for-derive-subdiagnostic.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
