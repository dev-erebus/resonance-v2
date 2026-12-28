FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    MPLBACKEND=Agg

WORKDIR /workspace
RUN pip install --no-cache-dir numpy==1.26.4 scipy==1.13.1 matplotlib==3.9.2

COPY scripts/ /workspace/scripts/
COPY artifacts/n30_unpacked/ /workspace/artifacts/n30_unpacked/
COPY paper/ /workspace/paper/
COPY docs/ /workspace/docs/

CMD ["python", "scripts/reproduce_n30_audit.py"]
