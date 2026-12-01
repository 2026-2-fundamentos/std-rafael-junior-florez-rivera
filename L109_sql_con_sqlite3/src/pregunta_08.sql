-- Agrupa tbl2 por el anio extraido de c23 para calcular el promedio anual de c21.
SELECT STRFTIME('%Y', c23) AS year, AVG(c21)
FROM tbl2
GROUP BY year
ORDER BY year;
