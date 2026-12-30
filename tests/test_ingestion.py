from src.agents.ingestion import run_ingestion_agent


def test_text_ingestion(tmp_path):
    sample = tmp_path / "sample.txt"
    sample.write_text(
        "ARIA is a multi-document question answering assistant. "
        "Employees receive twenty days of paid leave each year. "
        "Leave requests must be approved by a manager in advance. "
        "Unused leave can be carried over for up to one quarter.\n"
    )

    chunks = run_ingestion_agent(str(sample))

    assert len(chunks) > 0
    assert "content" in chunks[0]
    assert "chunk" in chunks[0]