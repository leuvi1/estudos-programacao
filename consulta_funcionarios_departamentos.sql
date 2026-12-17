SELECT d.nome_depto, d.gestor, f.nome
FROM departamentos_ti d 
LEFT JOIN funcionarios f 
ON d.id_depto = f.id_depto
WHERE f.id_funcionarios IS NOT NULL;
