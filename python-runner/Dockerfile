FROM python:3.12-slim-bookworm
RUN pip install --no-cache-dir numpy==2.2.6 pandas==2.2.3 matplotlib==3.10.3 scipy==1.15.3 scikit-learn==1.6.1 sympy==1.14.0 seaborn==0.13.2 \
    && useradd --uid 10001 --no-create-home --shell /usr/sbin/nologin learner
COPY --chown=root:root runner/main.py /opt/runner/main.py
ENV RUNNER_LANGUAGE=python
USER 10001:10001
WORKDIR /workspace
ENTRYPOINT []
CMD ["python3", "-I", "/opt/runner/main.py"]
