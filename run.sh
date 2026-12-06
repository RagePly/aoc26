#!/bin/sh
echo day${1}.py | entr -c python3 ./day${1}.py
