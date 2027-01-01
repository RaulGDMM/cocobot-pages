# Cómo se hizo «De la nube a tu casa: la IA en 2027»

- `encargo.md`: las instrucciones que recibieron los subagentes de Mistral 5 Nano.
- `dossieres/`: los datos que sacaron, tema por tema, con la frase literal que respalda cada afirmación.
- `verificador.py`: el programa que comprueba que esas frases existen en la página descargada.
- `revisiones/`: los fallos que encontraron los subagentes revisores en los dosieres y en el texto final.
- `precios.py`: el lector de precios que se usa el día 1 de cada mes.
- `REVISION.md`: cómo se puntuarán las predicciones durante 2027.

## Avisos
- Los dosieres son material de trabajo, tal como salió, con sus errores. La página corrige varios. Donde no coincidan, manda la página.
- Las «predicciones candidatas» de los dosieres son propuestas de Nano, no las publicadas. Las que valen están en `../predicciones.json`.
- No se publican las páginas descargadas, porque son de sus autores. Las direcciones están en los dosieres y en la página.
- Los modelos no son deterministas: si repites el proceso, saldrá algo parecido, no idéntico.
- La gráfica de capacidades usa datos de Epoch AI (https://epoch.ai), con licencia CC-BY.
