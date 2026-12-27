
# Stage 1: Shared base dependencies
FROM python:3.12-slim AS base
WORKDIR /app
COPY pyproject.toml .
RUN pip install --no-cache-dir -e .

# Stage 2: Development image (adds dev/test tools)
FROM base AS dev
RUN pip install --no-cache-dir pytest ruff
CMD ["pytest"]

# Stage 3: Production image (leaner runtime)
FROM base AS prod
COPY src/ ./src/
CMD ["python", "-m", "app"]
