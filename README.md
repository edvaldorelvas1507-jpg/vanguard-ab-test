# Vanguard A/B test: ¿mejora el nuevo diseño la finalización del proceso?

Proyecto 2 del Módulo 2 del bootcamp de Análisis de Datos de Ironhack.

Vanguard probó una interfaz nueva (grupo **Test**) frente a la antigua (grupo **Control**) entre el 15/03/2017 y el 20/06/2017. El proceso tiene cinco pasos: `start`, `step_1`, `step_2`, `step_3` y `confirm`. Solo se considera rentable el nuevo diseño si la tasa de finalización sube **al menos un 5 %**.

## Pregunta
¿La interfaz nueva aumenta la tasa de finalización lo suficiente para compensar su coste?

## Resultados principales

| Medida | Control | Test |
| --- | --- | --- |
| Tasa de finalización (clientes que llegan a `confirm`) | 65,6 % | 69,3 % |
| Visitas con algún retroceso | 20,5 % | 27,0 % |
| Tiempo total mediano (segundos) | 160 | 168 |

- **Finalización:** la mejora es estadísticamente significativa (z = -8,87; p = 7,0e-19).
- **Umbral del 5 %:** el enunciado es ambiguo, así que se probaron las dos lecturas. Con 5 puntos porcentuales no se alcanza (p = 0,999). Con 5 % relativo tampoco se puede asegurar (p = 0,064).
- **Retrocesos:** el nuevo diseño tiene más visitas en las que el cliente vuelve a un paso anterior.
- **Edad media:** 47,50 frente a 47,16 años. La diferencia es significativa (p = 0,016) pero irrelevante (0,34 años).

**Conclusión:** el diseño nuevo mejora la finalización, pero no hay evidencia de que llegue al umbral de rentabilidad, y genera más retrocesos.

## Evaluación del experimento
- **Reparto desigual:** 53,4 % Test frente a 46,6 % Control (p = 8,7e-53 frente a un 50/50). No sabemos si el diseño buscaba un 50/50.
- **Duración:** ambos grupos corrieron las mismas fechas (98 días).
- **Posible efecto novedad:** la ventaja del Test sobre el Control en finalización por visita baja con los meses (de +8,4 puntos en marzo a +1,1 en junio).
- **Datos adicionales útiles:** el criterio exacto de rentabilidad, el coste del cambio, el diseño del reparto y más meses de datos.

## Contenido del repositorio
- `notebooks/vanguard_ab_test.ipynb`: limpieza, KPI, tests de hipótesis, evaluación del experimento y exportación para Tableau.
- `vanguard_dashboard.twb`: dashboard de Tableau (finalización, tiempo por paso y retrocesos, con filtro por género).
- `src/`: funciones de apoyo en Python.

## Datos
Los datos son de Ironhack (clientes del experimento, demografía y registros web) y **no se suben a GitHub**: la carpeta `data/` está en `.gitignore`. Archivos esperados en `data/`:
- `df_final_demo.txt`
- `df_final_experiment_clients.txt`
- `df_final_web_data_pt_1.txt`
- `df_final_web_data_pt_2.txt`

## Gestión del proyecto
Tablero de Trello: https://trello.com/b/OgZDIu4g/vanguard-a-b-test-proyecto-2

## Presentación
Diapositivas online: [Vanguard_AB_test_resultados.pdf](https://github.com/edvaldorelvas1507-jpg/vanguard-ab-test/blob/main/slides/Vanguard_AB_test_resultados.pdf)

## Cómo reproducirlo
1. Crear un entorno virtual e instalar `pandas`, `numpy`, `scipy`, `statsmodels` y `jupyter`.
2. Poner los cuatro archivos de datos en `data/`.
3. Ejecutar el notebook de arriba abajo.
