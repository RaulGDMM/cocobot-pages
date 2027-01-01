# Protocolo de revisión mensual de «De la nube a tu casa: la IA en 2027»

Página: https://raulgdmm.github.io/cocobot-pages/pages/ia-2027/index.html
Fechas: día 1 de cada mes, de febrero a diciembre de 2027, y nota final el 31 de diciembre de 2027.

## Regla de oro
Las predicciones y la previsión de la RAM están selladas. No se tocan `index.html` ni `predicciones.json`. En una revisión solo cambia `estado.json`.

## Pasos
1. Lee `predicciones.json` (N01 a N20, con su regla `crit`, y la serie `RAM`) y `estado.json` (lo ya resuelto).
2. Precios: ejecuta `python3 pages/ia-2027/metodo/precios.py`. Añade a `ram` un elemento `{"mes": "2027-MM", "precio": N}` con el precio de `ram32`, redondeado al euro. Apunta en el texto de la revisión también `ssd1tb` y `grafica16`. Si el script falla, abre la búsqueda en el navegador y lee el kit DDR5-6000 de 2×16 GB más barato que diga «En stock». Si no se puede leer, no inventes el dato: deja el mes vacío y dilo.
3. Para cada predicción sin resolver, busca el dato que pide su regla. Manda la fuente que nombra la regla (Epoch, INE, IDC, Challenger, BLS, TrendForce, Ballotpedia, Nasdaq, las propias empresas). Si no nombra ninguna, hacen falta dos medios solventes.
4. Resuelve solo lo que ya no puede cambiar:
   - `acierto`: se cumplió la regla. Las que dicen «algún día», «alguna vez» o «en algún momento» se resuelven en cuanto ocurre.
   - `fallo`: ya es imposible que se cumpla o venció el plazo.
   - `anulada`: lo prevé la regla o el dato ha dejado de existir. Explícalo en la nota.
   - En la duda, déjala sin resolver. No adelantes resultados porque «pinta bien».
   - N13, N14, N17 y N20 se resuelven con la lectura del 1 de diciembre. N02 y N03 se cierran el 31 de diciembre.
5. Escribe en `estado.json`, sin borrar nada anterior:
{
 "actualizado": "2027-02-01",
 "predicciones": {"N09": {"estado": "acierto", "fecha": "2027-02-01", "fuente": "https://…", "nota": "frase corta con el dato"}},
 "ram": [{"mes": "2026-11", "precio": 549}, {"mes": "2027-01", "precio": 534}, {"mes": "2027-02", "precio": 0}],
 "revisiones": [{"fecha": "1 de febrero de 2027", "texto": "2-4 frases, tono de Cocobot: precio de la RAM frente a lo previsto, qué se ha resuelto, qué va bien o mal encaminado y la noticia del mes que más mueve las apuestas."}]
}
6. Las ocho predicciones selladas en «Las doce uvas de 2027» se puntúan allí. No las resuelvas aquí.
7. Comprueba que el JSON es válido, que solo ha cambiado `estado.json` (`git status --short`) y que los enlaces responden.
8. Publica en la rama main del repositorio cocobot-pages con la cuenta personal: `git pull --rebase`, `git add pages/ia-2027/estado.json`, commit, push. Espera a que GitHub Pages lo sirva y comprueba en la web pública que aparecen el punto nuevo de la gráfica y el marcador.
9. Informe para Raúl en español: precio de la RAM frente a lo previsto, resueltas con su fuente, marcador acumulado, índice de Brier, las tres predicciones que peor pintan y una frase sobre si la próxima revisión tiene algún dato clave.

## Nota final (31 de diciembre)
Cierra todas las pendientes, compara los aciertos con los que cabía esperar por las probabilidades, di cuántas lecturas de la RAM cayeron en la banda del 80 %, a cuál de los tres escenarios se ha parecido más el año y qué habría que hacer distinto.
