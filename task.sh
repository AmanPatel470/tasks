#!/bin/bash

URL="https://www.amfiindia.com/spages/NAVAll.txt"

data=$(curl -s "$URL")

echo -e "Scheme Name\tAsset Value" > data.tsv
echo "$data" | awk -F';' 'NR > 1 {print $4 "\t" $7}' >> data.tsv

echo "[" > data.json
echo "$data" | awk -F';' 'NR > 1 {printf "{\"schemeName\":\"%s\",\"assetValue\":\"%s\"}%s", $4, $7, (NR==1 || NR==2 ? "" : ",\n")}' | sed '$s/,$//' >> data.json
echo "]" >> data.json

echo "Data saved to data.tsv and data.json"