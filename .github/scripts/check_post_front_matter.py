"""Check that Jekyll can find the front matter at the top of each robot post."""

from pathlib import Path


def main():
    root = Path(__file__).resolve().parents[2]
    invalid_posts = []
    for post in sorted((root / "_posts").rglob("*.md")):
        with post.open("rb") as source:
            first_line = source.readline()
        if first_line.rstrip(b" \t\r\n") != b"---":
            invalid_posts.append(post.relative_to(root).as_posix())

    for post in invalid_posts:
        print(f"{post}:1: expected '---' on the first line of the robot post")
    return bool(invalid_posts)


if __name__ == "__main__":
    raise SystemExit(main())
