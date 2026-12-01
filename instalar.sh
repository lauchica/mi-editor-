#!/bin/bash
# Instala las herramientas del editor en una sesión nueva en la nube.
set -e
# Whisper (desde PyPI; el índice de PyTorch suele estar bloqueado en la nube)
pip3 install --break-system-packages -q torch openai-whisper
# yt-dlp
pip3 install --break-system-packages -q yt-dlp
# HyperFrames y sus skills para Claude
npm install -g hyperframes
npx hyperframes skills update hyperframes hyperframes-cli hyperframes-registry media-use
# Skill effects (opcional): su propio entorno de Python
if [ -f .claude/skills/effects/scripts/setup.sh ]; then
  apt-get install -y -q libegl1 libgles2 || true
  bash .claude/skills/effects/scripts/setup.sh
fi
ffmpeg -version | head -1; whisper --help > /dev/null && echo "whisper ok"; hyperframes --version
