# The `Deref` trait and deref coercion

- Open when comparing a number with a reference gives E0277 until `*` is used. [Treating Smart Pointers Like Regular References: Following the Reference to the Value](following-the-reference-to-the-value.md).
- Open when the `*` operator should read a boxed value. [Using `Box<T>` Like a Reference](using-box-t-like-a-reference.md).
- Open when the compiler reports E0614, type cannot be dereferenced. [Defining Our Own Smart Pointer `MyBox<T>`](defining-our-own-smart-pointer.md).
- Open when writing `type Target` and `fn deref`, or asking what `*y` runs behind the scenes. [Implementing the `Deref` Trait](implementing-the-deref-trait.md).
- Open when passing a pointer to a string where a slice is expected compiles without a cast. [Using Deref Coercion in Functions and Methods: Calling a `&str` function with a `&MyBox<String>`](calling-a-and-str-function-with-a-and-my-box.md).
- Open when asking which `deref` calls the compiler inserts for `hello(&m)`, and whether they cost anything at run time. [The code needed without deref coercion](the-code-needed-without-deref-coercion.md).
- Open when asking whether `&mut T` turns into `&U` and why never the reverse. [Handling Deref Coercion with Mutable References through `DerefMut`](handling-deref-coercion-with-mutable-references.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
