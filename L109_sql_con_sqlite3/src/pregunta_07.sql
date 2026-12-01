-- Excluye categorias A y B en K0 y valores 200 y 900 en c13 ordenando por fecha c14.
SELECT *
FROM tbl1
WHERE K0 NOT IN ('A', 'B')
  AND c13 NOT IN (200, 900)
ORDER BY c14 ASC;
