# syntax=docker/dockerfile:1
# Copyright (c) 2026 Ashutosh Sinha. All rights reserved. Sūci Platform. Proprietary: see LICENSE.
# PostgreSQL 17 as Sūci runs it: pgvector (PostgreSQL License) and pg_textsearch (Tiger Data, PostgreSQL License), both pinned by digest.
#   docker build -t suci-platform/postgres:17 suci-platform/postgres
FROM pgvector/pgvector:pg17@sha256:5b07d56d9dff59b4dcfa6bb385f1870c9c4a2f30389bab4444e8d361e0739061 AS base

FROM base AS pkg-amd64
ADD --checksum=sha256:d94b3efa913381ef62f6ac49ee7d89d672794275a94e817cf0d1bc8bb30c33e0 https://github.com/timescale/pg_textsearch/releases/download/v1.6.1/pg-textsearch-v1.6.1-pg17-amd64.zip /pkg.zip
FROM base AS pkg-arm64
ADD --checksum=sha256:8669cb8ef590664dea17b9628f248fa4115093b3c8b784a0fd2c032c492021df https://github.com/timescale/pg_textsearch/releases/download/v1.6.1/pg-textsearch-v1.6.1-pg17-arm64.zip /pkg.zip

ARG TARGETARCH
FROM pkg-${TARGETARCH} AS unpack
RUN perl -MIO::Uncompress::Unzip=unzip,\$UnzipError -e 'unzip("/pkg.zip" => "/pkg.deb", BinModeOut => 1) or die $UnzipError' && dpkg-deb -x /pkg.deb /out

FROM base
COPY --from=unpack /out/usr/ /usr/
# pg_textsearch works only when it is loaded at start
RUN echo "shared_preload_libraries = 'pg_textsearch'" >> /usr/share/postgresql/postgresql.conf.sample
