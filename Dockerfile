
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
RUN mkdir -p /run/sshd
RUN apt-get update && apt-get install -y --no-install-recommends curl python3-venv && apt-get clean && rm -rf /var/lib/apt/lists/*

#RUN apt-get update && apt-get install -y --no-install-recommends openssh-server  && apt-get clean && rm -rf /var/lib/apt/lists/*

# 1. Configure SSHD to allow root login, password auth, and use PAM
#RUN sed -i 's/#PermitRootLogin.*/PermitRootLogin yes/' /etc/ssh/sshd_config \
#    && sed -i 's/#PasswordAuthentication.*/PasswordAuthentication yes/' /etc/ssh/sshd_config \
#    && sed -i 's/UsePAM no/UsePAM yes/' /etc/ssh/sshd_config

# 2. Configure PAM for sshd to trust any password via pam_permit.so
#RUN echo "auth sufficient pam_permit.so" > /etc/pam.d/sshd \
#    && echo "account sufficient pam_permit.so" >> /etc/pam.d/sshd \
#    && echo "session sufficient pam_permit.so" >> /etc/pam.d/sshd

# 3. Unlock the root account (required if root has no password set)
#RUN passwd -d root

RUN cd games-nn/src/games/scripts && ./04_requirements_uv.sh 
RUN curl -LsSf https://hf.co/cli/install.sh | bash -s -- --exclude-skill
#RUN echo 'export PATH="/root/.local/bin:$PATH"' >> ~/.bashrc 
RUN mkdir -p /root/.ssh && chmod 700 /root/.ssh
SHELL ["/bin/bash", "-c"]
RUN . /root/.bashrc
#RUN cd games-nn/src/games/scripts && ./10_setup_folders.sh
EXPOSE 5000
EXPOSE 22 
RUN echo "nn"
CMD ["sleep", "infinity"]
#CMD ["/usr/sbin/sshd", "-D", "-e"]

