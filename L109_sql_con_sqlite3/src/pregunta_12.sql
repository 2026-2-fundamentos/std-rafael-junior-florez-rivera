-- Calcula el maximo y el minimo de c12 en tbl1 para cada grupo de K0.
SELECT K0, MAX(c12), MIN(c12)
FROM tbl1
GROUP BY K0
ORDER BY K0;
