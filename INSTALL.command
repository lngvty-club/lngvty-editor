#!/bin/bash
cd "$(dirname "$0")" && bash install.sh && bash selftest.sh
echo; read -n 1 -s -r -p "Done. Press any key to close this window."
