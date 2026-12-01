-- Promedia c12 por cada K0 en tbl1 considerando solo registros con c13 mayor a 400.
SELECT K0, AVG(c12)
FROM tbl1
WHERE c13 > 400
GROUP BY K0
ORDER BY K0;
