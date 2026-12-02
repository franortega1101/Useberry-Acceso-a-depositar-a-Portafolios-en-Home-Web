# Prototipos · Acceso a depositar en Home web

Réplica navegable de Racional Web con **datos ficticios**, para el test en Useberry.

- **Menú:** `index.html` lista todas las versiones con su link.
- **Una página por versión:** `home/`, `t1c/`, `t1t/`, `t2c/`, `t2a/`, `t2b/`. Cada una parte fija en su versión y sin el menú de propuestas.
- **Snippet de Useberry:** va al final del `<body>` de cada página.
- **Cómo actualizar:** reemplazar `src/prototipo.html` por la versión nueva del prototipo y correr `python3 build.py`. Las versiones se definen en `prototipos.json`.
- `prueba-cafe/`: sitio de prueba anterior (café ficticio) para probar Useberry.
- **Pantalla final única por versión:** `<versión>/listo/` (por ejemplo `t1c/listo/`). Todos los caminos (Khipu o "Copiar datos") terminan ahí; es la URL de "Task completion" en Useberry. El título de esa página dice la vía, el destino y la distribución final.
