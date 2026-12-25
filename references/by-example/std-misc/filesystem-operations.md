# Filesystem Operations with `std::fs`

The `std::fs` module contains several functions that deal with the filesystem.

The full example is in [filesystem-operations-example.rs](../../../assets/by-example/filesystem-operations-example.rs), 100 lines. It is marked `ignore` upstream.

Here's the expected successful output:

```shell
$ rustc fs.rs && ./fs
`mkdir a`
`echo hello > a/b.txt`
`mkdir -p a/c/d`
`touch a/c/e.txt`
`ln -s ../b.txt a/c/b.txt`
`cat a/c/b.txt`
> hello
`ls a`
> "a/b.txt"
> "a/c"
`rm a/c/e.txt`
`rmdir a/c/d`
```

And the final state of the `a` directory is:

```shell
$ tree a
a
|-- b.txt
`-- c
    `-- b.txt -> ../b.txt

1 directory, 2 files
```

An alternative way to define the function `cat` is with `?` notation:

```rust,ignore
fn cat(path: &Path) -> io::Result<String> {
    let mut f = File::open(path)?;
    let mut s = String::new();
    f.read_to_string(&mut s)?;
    Ok(s)
}
```

## See also:

[`cfg!`](../attributes/conditional-compilation-with-cfg.md)

Source: [`fs`](https://doc.rust-lang.org/1.100.1/rust-by-example/std_misc/fs.html).
