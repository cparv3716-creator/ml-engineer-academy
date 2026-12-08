FROM eclipse-temurin:21-jdk-jammy
RUN apt-get update && apt-get install -y --no-install-recommends python3 \
    && rm -rf /var/lib/apt/lists/* \
    && useradd --uid 10001 --no-create-home --shell /usr/sbin/nologin learner
COPY --chown=root:root runner/main.py /opt/runner/main.py
ENV RUNNER_LANGUAGE=java
USER 10001:10001
WORKDIR /workspace
ENTRYPOINT []
CMD ["python3", "-I", "/opt/runner/main.py"]
