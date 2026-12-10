SELECT d.nome_depto, d.gestor,
			COUNT(f.nome) AS Qtd_funcionarios,
            SUM(f.salario) AS Total_salarios
FROM departamentos_ti d 
LEFT JOIN funcionarios f 
ON d.id_depto = f.id_depto
GROUP BY d.nome_depto, d.gestor;    
