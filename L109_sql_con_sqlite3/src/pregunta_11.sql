-- Cuenta cuantas filas de tbl1 tienen fecha c14 en 2018 devolviendo el anio y el conteo.
SELECT STRFTIME('%Y', c14) AS year, COUNT(*)
FROM tbl1
WHERE STRFTIME('%Y', c14) = '2018'
GROUP BY year;
