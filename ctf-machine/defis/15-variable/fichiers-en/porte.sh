#!/bin/sh
if [ "$(sh -c 'echo $SAISON')" = hiver ] && [ -n "$SAISON" ]; then
	echo ZmxhZ19kZXNfZm91c3s4UzZYR05VUVQ5V05KU30= | base64 -d
	echo
else
	echo 'Not yet. Read the task again.'
	exit 1
fi
