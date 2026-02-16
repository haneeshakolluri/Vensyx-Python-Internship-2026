def stream_documents(lines):
    for line in lines:
        yield line.strip()
