
# Stage 1: Shared base dependencies
#FROM pytorch/pytorch:2.16.0-cuda13.5-cudnn9-runtime AS base
FROM python:3.12-slim AS base
WORKDIR /root/workspace
RUN mkdir games-nn
COPY . games-nn/.
#RUN pip install --no-cache-dir -e .

# Stage 2: Development image (adds dev/test tools)
FROM python:3.12-slim  AS llm 
#RUN pip install --no-cache-dir pytest ruff
RUN echo "llm"
CMD ["bash"]

# Stage 3: Production image (leaner runtime)
FROM base AS nn
RUN apt-get update && apt-get install -y python3-pip wget curl git python3-venv libgl1 libglib2.0-0 && apt-get clean && rm -rf /var/lib/apt/lists/*
RUN cd games-nn/src/games/scripts && ./06_clone_vjepa2.sh
RUN cd games-nn/src/games/scripts && ./04_requirements_uv.sh 
RUN curl -LsSf https://hf.co/cli/install.sh | bash -s -- --exclude-skill
#RUN echo 'export PATH="/root/.local/bin:$PATH"' >> ~/.bashrc 
SHELL ["/bin/bash", "-c"]
RUN . /root/.bashrc
#RUN cd games-nn/src/games/scripts && ./10_setup_folders.sh
EXPOSE 5000 
RUN echo "nn"
CMD ["bash"]
