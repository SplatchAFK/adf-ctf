#!/bin/sh
secret=$(base64 -d < .registre)
if [ $# -ne 1 ]; then
	echo "Usage: sh guichet.sh YOUR_NAME"
	exit 2
fi
eval "echo Hello $1, the counter is closed."
