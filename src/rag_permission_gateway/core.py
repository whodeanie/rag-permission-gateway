from dataclasses import dataclass

@dataclass(frozen=True)
class Chunk:
    chunk_id: str
    text: str
    allowed_groups: set[str]

def filter_chunks(user_groups: set[str], chunks: list[Chunk]) -> dict:
    allowed, denied = [], []
    for chunk in chunks:
        (allowed if user_groups & chunk.allowed_groups else denied).append(chunk.chunk_id)
    return {
        "allowed": [chunk for chunk in chunks if chunk.chunk_id in allowed],
        "denied_ids": denied,
        "decision_count": len(chunks),
    }
