# Cómo se hizo «Las doce uvas de 2027»

- `encargo.md`: las instrucciones que recibieron los subagentes de Mistral 5 Nano.
- `dossieres/`: los datos que sacaron, ámbito por ámbito, con la frase literal que respalda cada afirmación.
- `verificador.py`: el programa que comprueba que esas frases existen en la página descargada.
- `revisiones/`: los fallos que encontraron los subagentes revisores en los dossieres (`a`, `b`) y en el texto final (`final_1`, `final_2`).
- `REVISION.md`: cómo se puntuarán las predicciones durante 2027.

## Avisos
- Los dossieres son material de trabajo, tal como salió, con sus errores. La página corrige varios. Donde no coincidan, manda la página.
- El de ciencia (`10-ciencia-salud.json`) tiene texto dañado: el modelo entró en un bucle de repetición. Las citas literales son buenas, pero ese apartado de la página se escribió directamente desde las fuentes.
- Las «predicciones candidatas» de los dossieres son propuestas de Nano, no las publicadas. Las que valen están en `../predicciones.json`.
- No se publican las páginas descargadas, porque son de sus autores. Todas las direcciones están en los dossieres y en la página.
- Los modelos no son deterministas: si repites el proceso, saldrá algo parecido, no idéntico.
