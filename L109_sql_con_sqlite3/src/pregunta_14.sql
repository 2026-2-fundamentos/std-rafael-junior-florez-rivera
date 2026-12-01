-- Une tbl1 y tbl2 por K1 para promediar c21 por K0 sobre registros con c13 mayor a 400.
SELECT tbl1.K0, AVG(tbl2.c21)
FROM tbl1
INNER JOIN tbl2 ON tbl1.K1 = tbl2.K1
WHERE tbl1.c13 > 400
GROUP BY tbl1.K0
ORDER BY tbl1.K0;
