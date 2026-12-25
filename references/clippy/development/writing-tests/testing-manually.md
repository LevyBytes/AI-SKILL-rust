# Running the local Clippy on one file

## Testing Manually

Manually testing against an example file can be useful if you have added some
`println!`s and the test suite output becomes unreadable.

To try Clippy with your local modifications, run from the working copy root.

```sh
$ cargo dev lint input.rs
```

Source: [`writing_tests`](https://doc.rust-lang.org/1.100.1/clippy/development/writing_tests.html#testing-manually).
