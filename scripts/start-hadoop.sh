#!/bin/bash
# Inicia los demonios de Hadoop en modo pseudo-distribuido (sin SSH)
source "$(dirname "$0")/env.sh"
hdfs --daemon start namenode
hdfs --daemon start datanode
yarn --daemon start resourcemanager
yarn --daemon start nodemanager
mapred --daemon start historyserver
sleep 5
jps
