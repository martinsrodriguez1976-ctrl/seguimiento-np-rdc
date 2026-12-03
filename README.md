# Tracking – Seguimiento de Notas de Pedido RDC

App de indicadores de NP despachadas (abiertas vs. cerradas y su composición), construida con la API de seguimiento de Gestionarme.

Ver: https://martinsrodriguez1976-ctrl.github.io/seguimiento-np-rdc/

- `index.html`: la app autocontenida, con los datos embebidos.
- `np_historico.json`: datos crudos, una fila por entrega con su historial de estados.
- `plantilla.html` + `armar.py`: regeneran `index.html` a partir de un `np_historico.json` nuevo (`python armar.py np_historico.json`).
