# Uso:  source scripts/env.sh   (desde la carpeta del proyecto)
# LAB_HOME = carpeta raiz del proyecto, calculada a partir de este script
export LAB_HOME="$(cd "$(dirname "${BASH_SOURCE[0]:-$0}")/.." && pwd)"
export JAVA_HOME=/opt/homebrew/opt/openjdk@17/libexec/openjdk.jdk/Contents/Home
export HADOOP_HOME=/opt/homebrew/opt/hadoop/libexec
export HADOOP_CONF_DIR=$LAB_HOME/conf
export HADOOP_LOG_DIR=$LAB_HOME/logs
export PATH=$HADOOP_HOME/bin:$HADOOP_HOME/sbin:$PATH
