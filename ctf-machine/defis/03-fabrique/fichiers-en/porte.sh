#!/bin/sh
if [ -d atelier ] && [ -f atelier/plan.txt ] && [ ! -s atelier/plan.txt ]; then
	echo ZmxhZ19kZXNfZm91c3tRQlgyUk5KOFRHVVIyQX0= | base64 -d
	echo
else
	echo 'Not yet. Read the task again.'
	exit 1
fi
