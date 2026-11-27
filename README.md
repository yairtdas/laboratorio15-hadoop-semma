# Laboratorio 15 – Apache Hadoop + SEMMA

**Curso:** Inteligencia de Negocios – 6C24G · TECSUP
**Integrantes:** Yair Araujo, Victor Aucarure, David Carhuaz
**Profesor:** Jurgen Alvarez Chancasanampa

Instalación y configuración de **Apache Hadoop 3.5.0** en modo pseudo-distribuido (HDFS, YARN y MapReduce) y procesamiento de 1 000 000 de ventas siguiendo la metodología **SEMMA** (Sample, Explore, Modify, Model, Assess).

## Estructura

```
conf/        Configuración de Hadoop (core, hdfs, yarn, mapred, hadoop-env)
scripts/     env.sh, start/stop, generador de datos, mapper, reducer y validación
datasets/    Texto de prueba para WordCount (el CSV de ventas se genera)
capturas/    Evidencias: capturas de terminal, interfaces web y gráficos
informe/     Informe del laboratorio (HTML; se exporta a PDF)
```

## Requisitos

- macOS o Linux con [Homebrew](https://brew.sh)
- `brew install hadoop` (instala Hadoop 3.5.0 + OpenJDK 17)
- Python 3 (para la fase Assess: `pip install pandas matplotlib`)

## Ejecución

```bash
source scripts/env.sh                      # define LAB_HOME, JAVA_HOME 17 y HADOOP_CONF_DIR
hdfs namenode -format                      # solo la primera vez
./scripts/start-hadoop.sh                  # NameNode, DataNode, ResourceManager, NodeManager, JobHistory

# SAMPLE
python3 scripts/generar_ventas.py 1000000 > datasets/ventas_2025.csv
hdfs dfs -mkdir -p /user/lab15/ventas
hdfs dfs -D dfs.blocksize=16777216 -put datasets/ventas_2025.csv /user/lab15/ventas/

# MODIFY + MODEL (Hadoop Streaming)
hadoop jar $HADOOP_HOME/share/hadoop/tools/lib/hadoop-streaming-*.jar \
  -D mapreduce.job.name=SEMMA_Ventas_2025 -D mapreduce.job.reduces=2 \
  -files scripts/mapper_ventas.py,scripts/reducer_ventas.py \
  -mapper 'python3 mapper_ventas.py' -reducer 'python3 reducer_ventas.py' \
  -input /user/lab15/ventas/ventas_2025.csv -output /user/lab15/salida_ventas

# ASSESS
python3 scripts/assess_semma.py .

./scripts/stop-hadoop.sh
```

Interfaces web: NameNode <http://localhost:9870> · YARN <http://localhost:8088> · JobHistory <http://localhost:19888>

## Resultados

| Indicador | Valor |
|---|---|
| Registros procesados | 1 000 000 |
| Registros válidos / descartados | 990 247 / 9 753 (0.98 %) |
| Bloques HDFS / tareas map / reduce | 4 / 4 (100 % data-local) / 2 |
| Validación contra pandas | 30 grupos idénticos, diferencia 0.0000 |
| Región con más ventas | Lima – S/ 999.3 M (40.1 %) |
