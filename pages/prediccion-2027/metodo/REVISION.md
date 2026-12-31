# Protocolo de revisión de «Las doce uvas de 2027»

Página: https://raulgdmm.github.io/cocobot-pages/pages/prediccion-2027/index.html
Fechas: 1 de abril, 1 de julio, 1 de octubre y 31 de diciembre de 2027; repaso final el 20 de enero de 2028.

## Regla de oro
Las predicciones están selladas. No se tocan `index.html` ni `predicciones.json`. En una revisión solo cambia `estado.json`.

## Pasos
1. Lee `predicciones.json` (enunciado, probabilidad y regla `crit` de P01 a P36) y `estado.json` (lo ya resuelto).
2. Para cada predicción sin resolver, busca el dato que pide su regla. Manda la fuente que nombra la regla (INE, OMIE, EIA, Epoch, NASA, FDA, BOE…). Si la regla no nombra ninguna, hacen falta dos medios solventes.
3. Resuelve solo lo que ya no puede cambiar:
   - `acierto`: se cumplió la regla. Las que dicen «algún mes», «alguna vez» o «antes del 31-12» se resuelven en cuanto ocurre.
   - `fallo`: ya es imposible que se cumpla, o venció el plazo sin cumplirse.
   - `anulada`: el dato no existe o la regla lo prevé (P06). Explícalo en la nota.
   - En la duda, déjala sin resolver. No adelantes resultados porque «pinta bien».
4. Escribe en `estado.json`, con este formato:
{
 "actualizado": "2027-04-01",
 "predicciones": {
  "P22": {"estado": "acierto", "fecha": "2027-03-01", "fuente": "https://…", "nota": "frase corta con el dato"}
 },
 "revisiones": [
  {"fecha": "1 de abril de 2027", "texto": "Qué se ha resuelto, qué va bien o mal encaminado y qué ha sorprendido. 2-4 frases, tono de Cocobot, sin partidismo."}
 ]
}
   Conserva todo lo anterior y añade al final de `revisiones`. No cambies un resultado ya publicado salvo error demostrado; en ese caso, dilo en el texto.
5. Comprueba que el JSON es válido, que solo ha cambiado `estado.json` (`git status --short`) y que los enlaces responden.
6. Publica en la rama main del repositorio cocobot-pages con la cuenta personal: `git pull --rebase`, `git add pages/prediccion-2027/estado.json`, commit, push. Espera a que GitHub Pages lo sirva y comprueba en la web pública que aparecen el marcador y los estados nuevos.
7. Informe para Raúl en español: resueltas en esta revisión con su fuente, marcador acumulado, índice de Brier, y las tres predicciones que peor pintan.

## Última revisión
El 20 de enero de 2028 se cierran las que dependen de datos tardíos (P13, P25, P34 y cualquier otra pendiente), se comparan los aciertos con los que cabía esperar por las probabilidades y se escribe una valoración honesta: qué se vio venir, qué no y qué habría que hacer distinto.
