def tasa_finalizacion(datos):
    """Devuelve el % de clientes que llegan a 'confirm', por grupo."""
    total = datos.groupby("Variation")["client_id"].nunique()
    llegan = datos[datos["process_step"] == "confirm"].groupby("Variation")["client_id"].nunique()
    return (llegan / total * 100).round(1)
def tasa_retroceso(datos):
    """Devuelve el % de visitas con algún retroceso, por grupo."""
    con_retroceso = datos.groupby(["Variation", "visit_id"])["retroceso"].any()
    return (con_retroceso.groupby("Variation").mean() * 100).round(1)