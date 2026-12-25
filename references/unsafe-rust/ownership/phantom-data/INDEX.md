# `PhantomData`

- Open when the compiler reports an unused parameter, or a marker is needed with a certain variance, `Send` and drop behavior. [`PhantomData` and the Table of `PhantomData` patterns](phantom-data.md).
- Open when asking whether `Vec<T>` still needs a marker to say that it owns its elements. [Generic parameters and drop-checking](generic-parameters-and-drop-checking.md).
- Open when reading why the standard library's destructor accepts dangling references. [How std `Vec` uses `may_dangle` with `PhantomData`](how-std-vec-uses-may-dangle-with-phantom-data.md).
- Open when a container drops elements whose own destructors read borrowed data. [Drop glue of `T` under `may_dangle`](drop-glue-of-t-under-may-dangle.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
