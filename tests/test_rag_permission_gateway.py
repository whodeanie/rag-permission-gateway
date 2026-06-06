from rag_permission_gateway.core import Chunk, filter_chunks

def test_filters_chunks_by_group():
    chunks = [Chunk("public", "x", {"all"}), Chunk("finance", "y", {"finance"})]
    result = filter_chunks({"finance"}, chunks)
    assert [c.chunk_id for c in result["allowed"]] == ["finance"]
    assert result["denied_ids"] == ["public"]

def test_no_groups_gets_no_chunks():
    assert filter_chunks(set(), [Chunk("x", "x", {"admin"})])["allowed"] == []
