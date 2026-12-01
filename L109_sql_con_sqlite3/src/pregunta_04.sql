-- Filtra filas de tbl1 donde el primer caracter de c16 coincide con la letra en K0.
SELECT K0, c16
FROM tbl1
WHERE SUBSTR(c16, 1, 1) = K0;
