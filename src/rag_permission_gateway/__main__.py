from .core import Chunk, filter_chunks
def main():
    print(filter_chunks({"student"}, [Chunk("course-1", "notes", {"student"}), Chunk("staff", "key", {"staff"})]))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
