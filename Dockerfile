FROM python:3.13-slim

WORKDIR /app

RUN apt-get update -y \
    && apt-get install -y --no-install-recommends ffmpeg curl unzip \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/* \
    && curl -fsSL https://deno.land/install.sh | sh


ENV DENO_INSTALL="/root/.deno"
ENV PATH="${DENO_INSTALL}/bin:${PATH}"

RUN curl -Ls https://astral.sh/uv/install.sh | sh
ENV PATH="/root/.local/bin:${PATH}"

COPY pyproject.toml uv.lock ./

RUN uv sync --frozen --no-dev

COPY . .
RUN unzip -oq asian.zip

HEALTHCHECK --interval=60s --timeout=10s --start-period=120s \
    CMD test -z "$HEALTH_PORT" || curl -fsS "http://127.0.0.1:$HEALTH_PORT/health" || exit 1

CMD ["bash", "start"]
