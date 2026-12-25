# Running a registry: index and web API

- Open when deciding whether a Git index with a file server is enough or publishing support is needed. [Running a registry: the minimal setup and third-party servers](what-a-registry-needs.md).

## Index Format

- Open when setting the `dl` template, the `api` URL or `auth-required`, or serving `.crate` files. [Index format: index configuration in `config.json` and the download endpoint](index-config-and-download-endpoint.md).
- Open when computing where a package's entry is stored, or which names and versions the server should reject. [Index files: file paths, name restrictions and version uniqueness](index-files-and-package-names.md).
- Open when generating or parsing the line for one release: dependencies, checksum, features, `yanked` and `rust_version`, and how it differs from the publish API. [JSON schema of a package version in the index](index-json-schema.md).
- Open when implementing caching headers, authentication challenges and response codes for index files. [Index protocols: serving the index over `git` or `sparse` HTTP](index-protocols.md).

## Web API

- Open when implementing what all endpoints share, such as the `Authorization` header, the `errors` object and the `/me` page. [Web API: authorization, error format and the login URL](web-api-and-login.md).
- Open when handling `PUT /api/v1/crates/new`, with its length-prefixed JSON metadata and `.crate` bytes. [Publish: the endpoint that receives a new crate version](publish-endpoint.md).
- Open when a server must let `cargo yank` withdraw a version and `--undo` restore it. [Yank and unyank endpoints of a registry](yank-and-unyank-endpoints.md).
- Open when answering `cargo owner --list` with the users who may publish a crate. [Owners: list endpoint of a registry](listing-owners.md).
- Open when handling the PUT and DELETE requests behind `cargo owner --add` and `--remove`. [Owners: add and remove endpoints of a registry](adding-and-removing-owners.md).
- Open when answering `cargo search` with matching crates and a total count. [Search endpoint of a registry](search-endpoint.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
