# checkov:skip=CKV_DOCKER_3:cron must run as root to start the scheduled jobs
FROM ubuntu:26.04
# Versions not pinned: Ubuntu removes old package versions from its archive
# when it publishes security updates, which would break the build
# postfix is listed because mail needs it, and recommended packages are skipped
# hadolint ignore=DL3008
RUN apt-get update \
  && apt-get install -y --no-install-recommends python3 cron mailutils postfix \
  && rm -rf /var/lib/apt/lists/*
COPY . /opt/reviewer-stats
RUN chmod 777 /opt/reviewer-stats
CMD ["cron", "-f"]
