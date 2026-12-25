# Rustfix tests and the `.fixed` file

If the lint you are working on is making use of structured suggestions, the test
will create a `.fixed` file by running [rustfix](https://github.com/rust-lang/cargo/tree/master/crates/rustfix) for that test.
Rustfix will apply the suggestions
from the lint to the code of the test file and compare that to the contents of a
`.fixed` file.

Use `cargo bless` to automatically generate the `.fixed` file while running
the tests.

Source: [`adding_lints`](https://doc.rust-lang.org/1.100.1/clippy/development/adding_lints.html#rustfix-tests).
