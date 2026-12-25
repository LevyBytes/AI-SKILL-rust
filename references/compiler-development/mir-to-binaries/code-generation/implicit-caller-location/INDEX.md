# Implicit caller location: `#[track_caller]`

- Open when asking why `unwrap()` panics report the user's line and which RFC introduced that. [`#[track_caller]`: motivating example and history](motivation-and-history.md).
- Open when `Location::caller()` is evaluated by the interpreter, which walks up its stack frames. [`#[track_caller]`: reading the location, and in `const`](reading-caller-location.md).
- Open when an extra location argument is passed to calls, function pointers or trait object methods. [`#[track_caller]`: generating code for callees](generating-tracked-callees.md).
- Open when the attribute is rejected on a function, or is used on a trait method declaration or impl. [`#[track_caller]`: checking the attribute and traits](checking-the-attribute.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
