# A single-threaded web server

- Open when a program should accept connections on `127.0.0.1:7878`. [Building a Single-Threaded Web Server: Listening to the TCP Connection by binding a `TcpListener`](binding-a-tcp-listener-to-an-address.md).
- Open when one page load prints several connections, or the browser reports a reset. [Connection messages from the browser](connection-messages-from-the-browser.md).
- Open when the bytes a browser sends should be read from a `TcpStream`. [Reading the request with `BufReader`](reading-the-request-with-buf-reader.md).
- Open when gathering header lines until the empty line that ends them. [Collecting the request lines](collecting-the-request-lines.md).
- Open when asking what method, URI, version, headers and body look like on the wire. [Looking More Closely at an HTTP Request](looking-more-closely-at-an-http-request.md).
- Open when sending `HTTP/1.1 200 OK` back through the stream. [Writing a Response with a status line](writing-a-response.md).
- Open when a file should be sent as the body of the page. [Returning Real HTML with a `Content-Length` header](returning-real-html.md).
- Open when only `GET / HTTP/1.1` should receive the page. [Validating the Request and Selectively Responding: Responding only to a valid path](responding-only-to-a-valid-path.md).
- Open when unknown URLs should get an error status and their own HTML. [Returning a 404 page for other paths](returning-a-404-page-for-other-paths.md).
- Open when the success and error branches differ only in status line and file name. [Refactoring the response code](refactoring.md).
- Open when filtering these pages by name or keyword. [Topic catalog](topics.json).
