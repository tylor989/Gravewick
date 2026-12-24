#!/bin/bash
# Two functions with the same name at the top level: the later one silently wins. Prints nothing when all is well.
grep -oE '^(async )?function [A-Za-z0-9_]+' index.html | awk '{print $NF}' | sort | uniq -d
