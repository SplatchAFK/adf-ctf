#!/bin/sh
voulu=12001
code=$1
case $code in
	'' | *[!0-9]*) echo 'Usage: sh cadenas.sh CODE'; exit 2 ;;
esac
if [ $(( (code * 7919 + 1234) % 20011 )) -ne $voulu ]; then
	echo 'The padlock does not move.'
	exit 1
fi
etat=$code
for nombre in 87 30 202 81 229 39 197 40 196 90 130 210 167 38 165 73 49 245 182 255 12 47 175 57 199 250 220 45 84; do
	etat=$(( (etat * 1103 + 4721) % 65536 ))
	printf "\\$(printf %03o $(( nombre ^ (etat / 256) )))"
done
echo
