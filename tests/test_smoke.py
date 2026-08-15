def test_project_files():
    from pathlib import Path
    required = ["app.py", "rag_pipeline.py", "requirements.txt", "README.md"]
    for name in required:
        assert Path(name).exists()
