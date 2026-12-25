# Drop check

- Open when a value holding a dead reference goes out of scope and the compiler accepts or rejects it. [Drop check: borrows that may dangle when a value is dropped](drop-check.md).
- Open when following drop glue through owned fields, or predicting the drop order after a partial move. [How values are dropped, including partially moved locals](how-values-are-dropped.md).
- Open when computing which regions must still be valid when a place is only dropped later. [`dropck_outlives`: use-live and drop-live values](dropck-outlives.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
