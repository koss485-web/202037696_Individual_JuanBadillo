# 202037696_Individual_JuanBadillo

Proyecto final individual del curso Lenguajes Interpretados. Implementa un pipeline ETL para monitoreo industrial: carga CSV, valida registros, calcula estado operativo y genera un resumen.

## Ejecución
```bash
python -m src.main --input data/mediciones.csv --output data/resultados.csv
python benchmark.py
```

## Calidad
```bash
python -m pip install -r requirements.txt
flake8 src benchmark.py --max-line-length=79
```

## Evidencias pendientes
1. Crear repositorio público con nombre `202037696_Individual_JuanBadillo`.
2. Hacer commits separados y subirlos a GitHub.
3. Guardar capturas en `evidencias/`.
4. Ejecutar benchmark y copiar los resultados reales al informe.
