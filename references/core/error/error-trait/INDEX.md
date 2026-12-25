# `std::error::Error` trait and its methods

- Open when defining a custom error type, or checking what `Display`, `Debug` and `source` should each say. [`std::error::Error` trait](error-trait.md).
- Open when a wrapped lower-level error must be exposed, or a report should print every underlying error. [`Error`: following the cause chain with `source`, `sources` and the `Source` iterator](source-and-sources.md).
- Open when old error code implements or calls these methods and needs their replacements. [`Error`: deprecated `description` and `cause`](description-and-cause.md).
- Open when a custom error should offer typed context to whoever reports it. [`Error`: `provide`](provide.md).
- Open when a boxed or borrowed trait object must be tested for a concrete error type or turned back into it, with or without `Send` and `Sync`. [`Error`: downcasting `dyn Error` with `is`, `downcast_ref` and `downcast_mut`](downcasting.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
