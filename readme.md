Álvaro Dapena Salinas

Crypto Payments Infrastructure Dashboard – XRP vs Bitcoin
    Evaluación para pagos interbancarios

Objetivo del proyecto
    Este proyecto analiza la viabilidad operativa y económica de dos activos cripto —Bitcoin y XRP— como infraestructura de pagos interbancarios.
    El análisis se centra exclusivamente en métricas relevantes para entidades financieras, no en especulación de precio ni en valoración como activo de inversión.
    Se evalúan:
        • Coste medio por transacción (USD)
        • Coste agregado diario en fees
        • Número de transacciones diarias
        • Estabilidad y previsibilidad del coste
    El objetivo es determinar qué arquitectura se alinea mejor con los requisitos operativos de pagos de alto volumen y liquidaciones interbancarias.

Hipótesis
    Dado que XRP fue diseñado para transferencias rápidas y de bajo coste, se plantea la hipótesis de que presentará menor coste unitario por transacción, mayor previsibilidad de fees y mayor alineación operativa con pagos interbancarios de alto volumen.
    Bitcoin, por el contrario, prioriza seguridad y descentralización, lo que podría implicar mayor coste y mayor variabilidad transaccional.

Métricas analizadas
    Coste medio por transacción en USD, estimado diariamente.
    Coste agregado diario pagado en fees, utilizado como proxy de intensidad económica del uso de la red.
    Número de transacciones diarias como indicador de throughput operativo.
    Estabilidad del coste mediante cálculo de media, desviación estándar y coeficiente de variación (CV). El CV permite medir la previsibilidad relativa del coste.

Principales resultados (últimos 90 días analizados)
    XRP presenta fees unitarias varios órdenes de magnitud inferiores a Bitcoin.
    XRP muestra mayor número de transacciones diarias.
    Bitcoin genera significativamente mayor intensidad económica agregada en fees.
    La variabilidad relativa del coste es superior en Bitcoin.
    Estos resultados reflejan diferencias estructurales en modelo de incentivos y arquitectura técnica.

Implicaciones estratégicas
    Desde una perspectiva de infraestructura de pagos:
    XRP muestra mayor eficiencia operativa y previsibilidad de costes, características alineadas con flujos interbancarios recurrentes.
    Bitcoin refleja un modelo orientado a seguridad basada en competencia económica por espacio en bloque, adecuado para liquidaciones estratégicas de alto valor pero con mayor variabilidad de coste.
    La decisión entre ambas arquitecturas depende del peso relativo que se otorgue a eficiencia, estabilidad y robustez estructural.

Tecnologías utilizadas
    Python, Streamlit, Pandas, Matplotlib y APIs públicas como Blockchain.com y CoinGecko.

Cómo ejecutar el proyecto
    Clonar el repositorio mediante el comando: git clone https://github.com/tu-usuario/crypto_dashboard.git
    Acceder a la carpeta del proyecto: cd crypto_dashboard
    Instalar dependencias: pip install -r requirements.txt
    Ejecutar la aplicación: streamlit run app.py
    La aplicación se abrirá automáticamente en el navegador en la dirección http://localhost:8501.

Informe completo
    El análisis detallado, la metodología y el marco estructural comparativo están disponibles en el archivo report.pdf incluido en el repositorio.

Limitaciones
    No se incorpora volumen ajustado on-chain profesional debido a restricciones de acceso en APIs gratuitas.
    El análisis se basa en datos públicos y en un periodo temporal limitado.
    No constituye recomendación de inversión.
    
Contacto
Si el análisis resulta de interés o deseas discutir implicaciones estratégicas en infraestructura fintech, puedes contactarme vía LinkedIn.