"""
Aplicación para poblar una ontología RDF a partir de un archivo Excel
usando la librería RDFlib.

Autor: Manuel Cámara Serrano
Descripción:
Carga una ontología base y genera automáticamente individuos,
propiedades y relaciones a partir de un Excel.
"""

import pandas as pd
from rdflib import Graph, RDF, Literal, URIRef, Namespace, XSD


def crear_grafo():
    """
    Crea el grafo RDF cargando la ontología base.

    Returns:
        Graph: grafo RDF inicializado
        Namespace: namespace de la ontología
    """

    # Creamos un grafo vacío
    g = Graph()

    # Cargamos la ontología base
    g.parse("Futbol.rdf")

    # Definimos el namespace de la ontología
    ns = Namespace("http://www.semanticweb.org/pcvip/ontologies/2026/2/untitled-ontology-2#")

    # Asociamos un prefijo para facilitar lectura en RDF
    g.bind("fut", ns)

    return g, ns


def convertir_literal(valor):
    """
    Convierte un valor a un tipo RDF adecuado.

    Args:
        valor: dato leído desde Excel

    Returns:
        Literal o URIRef
    """
    import re

    # 🔹 Si es una URI -> relación entre individuos
    if isinstance(valor, str) and valor.startswith("http"):
        return URIRef(valor)

    # 🔹 Si es entero -> xsd:integer
    if isinstance(valor, int):
        return Literal(valor, datatype=XSD.integer)

    # 🔹 Si es decimal -> xsd:float
    if isinstance(valor, float):
        return Literal(valor, datatype=XSD.float)

    # 🔹 Si es string -> comprobar si es fecha
    if isinstance(valor, str):

        # Patrón de fecha
        patron_fecha = r"^\d{4}-\d{2}-\d{2}"

        # Si coincide con el formato de fecha
        if re.match(patron_fecha, valor):
            try:
                # Convertimos a datetime con pandas
                fecha = pd.to_datetime(valor)

                # Devolvemos como xsd:dateTime
                return Literal(fecha, datatype=XSD.dateTime)

            except Exception:
                # Si falla, se tratará como string
                pass

        # Si no es fecha -> texto normal
        return Literal(valor, datatype=XSD.string)

    # Por defecto -> convertir a string
    return Literal(str(valor), datatype=XSD.string)


def poblar(g, archivo_excel):
    """
    Añade individuos y propiedades al grafo desde Excel.

    Args:
        g (Graph): grafo RDF
        archivo_excel (str): ruta del Excel
    """

    # Leemos todas las hojas del Excel
    hojas = pd.read_excel(archivo_excel, sheet_name=None)

    # Recorremos cada hoja
    for clase, df in hojas.items():

        print(f"\nProcesando clase: {clase}")

        # Recorremos cada fila 
        for _, row in df.iterrows():

            # Verificamos que existe columna URI
            if "uri" not in df.columns or pd.isna(row["uri"]):
                continue

            # Creamos el sujeto 
            sujeto = URIRef(row["uri"])

            # Construimos URI de la clase
            clase_uri = sujeto.split("#")[0] + "#" + clase

            # Añadimos tipo RDF del individuo
            g.add((sujeto, RDF.type, URIRef(clase_uri)))

            # Recorremos columnas (propiedades)
            for col in df.columns:

                # Saltamos la columna URI
                if col == "uri":
                    continue

                valor = row[col]

                # Ignoramos valores vacíos
                if pd.isna(valor):
                    continue

                # Predicado (propiedad)
                predicado = URIRef(col)

                # Convertimos valor a tipo RDF adecuado
                objeto = convertir_literal(valor)

                # Añadimos triple al grafo
                g.add((sujeto, predicado, objeto))


def guardar(g):
    """
    Guarda el grafo RDF en un archivo XML.

    Args:
        g (Graph): grafo RDF
    """

    # Serializamos el grafo en formato RDF/XML
    g.serialize("futbol_final.rdf", format="xml")

    print("\nRDF generado: futbol_final.rdf")


def main():
    """
    Función principal del programa.
    """

    print("Iniciando proceso")

    # Creamos el grafo con ontología base
    g, ns = crear_grafo()

    # Poblamos la ontología con los datos del Excel
    poblar(g, "datos_futbol.xlsx")

    # Guardamos el resultado final
    guardar(g)

    print("Proceso completado")


if __name__ == "__main__":
    main()