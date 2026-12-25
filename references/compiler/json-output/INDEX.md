# JSON Output

- Open when telling messages apart by `$message_type`, or reading the spans, children and suggestions of an error. [JSON Output: message kinds and diagnostics](message-kinds-and-diagnostics.md).
- Open when a build tool must know when a metadata or link file is ready, through `--json=artifacts`. [Artifact notifications](artifact-notifications.md).
- Open when collecting lints about code that a later compiler will reject, through `--json=future-incompat`. [Future-incompatible reports](future-incompatible-reports.md).
- Open when finding `--extern` crates that the code never uses, through `--json=unused-externs`. [Unused Dependency Notifications](unused-dependency-notifications.md).
- Open when measuring how long linking or code generation takes from `section_timing` messages, which need `-Zunstable-options`. [Timings of compilation sections](timings.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
