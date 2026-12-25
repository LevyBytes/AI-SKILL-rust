# Argument parsing with `match`

Matching can be used to parse simple arguments:

The full example is in [argument-parsing-example.rs](../../../assets/by-example/argument-parsing-example.rs), 65 lines. It is marked `ignore` upstream.

If you named your program `match_args.rs` and compile it like this `rustc match_args.rs`, you can execute it as follows:

```shell
$ ./match_args Rust
This is not the answer.
$ ./match_args 42
This is the answer!
$ ./match_args do something
error: second argument not an integer
usage:
match_args <string>
    Check whether given string is the answer.
match_args {increase|decrease} <integer>
    Increase or decrease given integer by one.
$ ./match_args do 42
error: invalid command
usage:
match_args <string>
    Check whether given string is the answer.
match_args {increase|decrease} <integer>
    Increase or decrease given integer by one.
$ ./match_args increase 42
43
```

Source: [`matching`](https://doc.rust-lang.org/1.100.1/rust-by-example/std_misc/arg/matching.html).
