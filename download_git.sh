#!/bin/bash

echo "Reiniciando git..."
git reset --hard

echo "Ejecutando git pull..."
git pull
# https://git.storecheck.com/ko_sto/generate_report.git

echo "Dando permisos de +x"
sudo chmod +x ./run.sh
sudo chmod +x ./download_git.sh