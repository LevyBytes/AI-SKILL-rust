# Suggested workflows: check, check, and check again

## Suggested workflows

The full bootstrapping process takes quite a while.
Here are some suggestions to make your life easier.

## Check, check, and check again

When doing simple refactoring, it can be useful to run `./x check` continuously.
If you set up `rust-analyzer` as described above,
this will be done for you every time you save a file.
Here you are just checking that the
compiler can **build**, but often that is all you need (e.g., when renaming a
method).
You can then run `./x build` when you actually need to run tests.

In fact, it is sometimes useful to put off tests even when you are not 100% sure the code will work.
You can then keep building up refactoring commits and only run the tests at some later time.
You can then use `git bisect` to track down **precisely** which commit caused the problem.
A nice side-effect of this style
is that you are left with a fairly fine-grained set of commits at the end,
all of which build and pass tests.
This often helps reviewing.

Source: [`suggested`](https://github.com/rust-lang/rust/blob/1.100.1/src/doc/rustc-dev-guide/src/building/suggested.md).
