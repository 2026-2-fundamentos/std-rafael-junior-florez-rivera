-- Usa una subconsulta con MIN(c21) para retornar la fila completa con el menor valor de c21.
SELECT *
FROM tbl2
WHERE c21 = (SELECT MIN(c21) FROM tbl2);
