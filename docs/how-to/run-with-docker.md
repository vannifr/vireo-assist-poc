# How to run the demo in a container

For a machine without Python 3.14. The image installs from the hashed lockfile (`requirements.lock`) and runs as a
non-root user. `.env` is never copied into the image.

```bash
docker compose up --build        # then open http://127.0.0.1:8501
```

- **Offline demo mode** is the default. To use an LLM, put the key in `.env` ([how](run-with-an-llm-key.md)); compose
  passes it to the container as environment variables at run time.
- The conversation log lives in the named volume `vireo-data`; `docker compose down -v` removes it.
- The port is published on `127.0.0.1` only.
- Without compose: `docker build -t vireo-assist-poc . && docker run --rm -p 127.0.0.1:8501:8501 vireo-assist-poc`.

CI builds the image on every push ([ADR-0020](../adr/0020-tooling-configuration-and-container.md)).
