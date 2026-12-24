#!/bin/sh
secret="this is the copy, go and see the keeper"
if [ $# -ne 1 ]; then
	echo "Usage: sh guichet.sh YOUR_NAME"
	exit 2
fi
eval "echo Hello $1, the counter is closed."
