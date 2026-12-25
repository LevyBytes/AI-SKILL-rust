# `proc_macro::Diagnostic` struct, with its methods

- Open when reading the declaration and main documentation of `Diagnostic`, a structure representing a diagnostic message and associated children messages. [`proc_macro::Diagnostic` struct](diagnostic-struct.md).
- Open when a procedural macro should create its own compiler message, with or without a source location, and show it. [`Diagnostic`: `new`, `spanned` and `emit`](new-spanned-and-emit.md).
- Open when attaching a further explanation or suggestion to an existing compiler message, optionally at another location. [`Diagnostic`: child messages with `error`, `warning`, `note`, `help` and their `span_` forms](child-messages.md).
- Open when inspecting or changing the severity, text or locations of a compiler message before it is emitted. [`Diagnostic`: reading and setting `level`, `message` and `spans`, and listing `children`](level-message-spans-and-children.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
