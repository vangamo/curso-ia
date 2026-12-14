# Spark con el conector de Kafka, para el Módulo 3 de la Parte III (lecciones 09 y 12).
#
# Parte de la imagen de Spark del Módulo 2 (lección 03-02-05). Si no la tienes, constrúyela antes,
# desde codigo/03-datos/02-big-data-hadoop-y-spark/05-spark-en-tu-equipo/:
#
#   docker compose build
FROM bestiario-spark:local

USER root

# El conector de Kafka para Spark y lo que necesita, de Maven Central, con la versión de Spark de la
# imagen (4.3.0). Se descargan al construir la imagen, así que los trabajos no necesitan red, y se
# comprueba la suma de cada fichero para que nadie pueda colar otro.
ARG MAVEN=https://repo1.maven.org/maven2
RUN cd /opt/spark/jars \
    && curl -fsSLO $MAVEN/org/apache/spark/spark-sql-kafka-0-10_2.13/4.3.0/spark-sql-kafka-0-10_2.13-4.3.0.jar \
    && curl -fsSLO $MAVEN/org/apache/spark/spark-token-provider-kafka-0-10_2.13/4.3.0/spark-token-provider-kafka-0-10_2.13-4.3.0.jar \
    && curl -fsSLO $MAVEN/org/apache/kafka/kafka-clients/3.9.2/kafka-clients-3.9.2.jar \
    && curl -fsSLO $MAVEN/org/apache/commons/commons-pool2/2.13.1/commons-pool2-2.13.1.jar \
    && printf '%s\n' \
       "3e458fbf575e8bcdb58f2f3b1a6c51b60e47a75c627f242bc6911fb04de6939b  spark-sql-kafka-0-10_2.13-4.3.0.jar" \
       "e36eeca0a3950518567fa8d744e9948880fdc79a478baadad00e305d145d97c9  spark-token-provider-kafka-0-10_2.13-4.3.0.jar" \
       "014b4ef36884478a932641818b080c36a8f8e2e92dc771e800c9d2694f4f83d8  kafka-clients-3.9.2.jar" \
       "f77a5060d6936a9144023584232f9de3f2248f1abfe156e9d31795f18770674f  commons-pool2-2.13.1.jar" \
       | sha256sum -c -

USER spark
