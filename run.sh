#!/bin/bash
for i in $(ls); do if [ -f $i]; then echo file $i; fi; done
