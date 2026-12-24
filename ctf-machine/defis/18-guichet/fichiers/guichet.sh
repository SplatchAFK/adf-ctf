#!/bin/sh
secret="ceci est la copie, va voir le gardien"
if [ $# -ne 1 ]; then
	echo "Usage : sh guichet.sh TON_NOM"
	exit 2
fi
eval "echo Bonjour $1, le guichet est ferme."
