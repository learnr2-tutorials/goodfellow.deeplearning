emma.txt.gz

The full text of Emma (1815) by Jane Austen, from Project Gutenberg, eBook
#158 (https://www.gutenberg.org/ebooks/158), plain-text UTF-8 edition
(https://www.gutenberg.org/cache/epub/158/pg158.txt), "most recently updated:
June 21, 2026", downloaded 2026-12-27.

The novel is in the public domain. The file keeps every line of the eBook
between the "*** START OF THE PROJECT GUTENBERG EBOOK EMMA ***" and
"*** END OF THE PROJECT GUTENBERG EBOOK EMMA ***" markers, which removes
Project Gutenberg's header and license, as its license allows for a copy
that carries no Project Gutenberg trademark. Line endings were changed from
CRLF to LF, blank lines at the start and end were removed, and the result
(897,480 bytes, 880,425 characters) was compressed with gzip (mtime 0):

    lines = open("pg158.txt", encoding="utf-8").read().split("\n")
    start = next(i for i, l in enumerate(lines) if l.startswith("*** START OF"))
    end = next(i for i, l in enumerate(lines) if l.startswith("*** END OF"))
    body = "\n".join(lines[start + 1:end]).strip("\n\r ") + "\n"
    with gzip.GzipFile("emma.txt.gz", "wb", mtime=0) as f:
        f.write(body.encode("utf-8"))

Used by inst/tutorials/applications/ (Chapter 12), which reads it with
Python's gzip module.
